extends SceneTree
## Rules, content and invariant tests for Compile Errors: The Extra Zero.
## Run: godot --headless --path . --script tests/test_rules.gd

const E = preload("res://scripts/engine.gd")
const DATA_PATH := "res://data/levels.json"

var checks := 0
var fails := 0


func check(cond: bool, label: String) -> void:
	checks += 1
	if not cond:
		fails += 1
		if fails <= 60:
			printerr("FAIL ", label)


func _finish() -> void:
	if fails == 0:
		print("RULES PASS %d checks, 0 fails" % checks)
		quit(0)
	else:
		printerr("RULES FAIL %d checks, %d fails" % [checks, fails])
		quit(1)


func _flags_for(mask: int, n: int) -> Array:
	var out: Array = []
	out.resize(n)
	for i in range(n):
		out[i] = ((mask >> i) & 1) == 1
	return out


func _check_page(page: Dictionary, label: String) -> Dictionary:
	var entries: Array = page.get("entries", [])
	var n: int = entries.size()
	check(n >= 3 and n <= 8, label + " entry count 3..8")
	check(E.entry_count(page) == n, label + " entry_count agrees")
	var bases: Array = []
	var labels := {}
	for e in entries:
		var d: Dictionary = e
		var b: int = int(d.get("base", 0))
		bases.append(b)
		check(b > 0, label + " base positive")
		check(b % 10 != 0, label + " base does not end in zero")
		var lab := str(d.get("label", ""))
		check(lab.strip_edges() != "", label + " label nonempty")
		check(not labels.has(lab), label + " label unique")
		labels[lab] = true
	var base_sum := 0
	var manual_base := 0
	for i in range(n):
		manual_base += int(bases[i])
		base_sum += E.entry_base(page, i)
	check(base_sum == manual_base, label + " base total sums entries")
	check(E.entry_base(page, -1) == 0 and E.entry_base(page, n) == 0, label + " entry_base out of range returns zero")
	var target: int = E.target_total(page)
	check(target > base_sum, label + " target exceeds unzeroed column")
	var par: int = int(page.get("par", -1))
	var budget: int = int(page.get("budget", -1))
	check(par >= 1 and par <= 4, label + " par 1..4")
	check(budget == par + 8, label + " budget is par + 8")
	var zeros: Array = E.zero_flags(page)
	check(zeros.size() == n, label + " zero flags size")
	check(E.count_on(zeros) == 0, label + " opening flags all off")
	check(E.current_total(page, zeros) == base_sum, label + " opening total is base sum")
	check(not E.is_solved(page, zeros), label + " opening page unsolved")
	check(E.gap(page, zeros) == target - base_sum, label + " opening gap")
	var correct: Array = E.correct_flags(page)
	check(correct.size() == n, label + " correct flags size")
	check(E.count_on(correct) == par, label + " correct count equals par")
	check(E.current_total(page, correct) == target, label + " correct total equals target")
	check(E.gap(page, correct) == 0, label + " correct gap is zero")
	check(E.is_solved(page, correct), label + " correct flags solved")
	check(E.matches_solution(page, correct), label + " correct flags match solution")
	check(E.hint_index(page, correct) == -1, label + " no hint when correct")
	check(E.normalize_flags(page, [true]).size() == n, label + " normalize pads to n")
	check(E.normalize_flags(page, [true])[0] == true, label + " normalize preserves supplied flag")
	# Toggle round trip for every entry.
	for i in range(n):
		var t1: Array = E.toggle_flag(zeros, i)
		check(bool(t1[i]), label + " single toggle on at %d" % i)
		check(E.count_on(t1) == 1, label + " single toggle count at %d" % i)
		check(E.current_total(page, t1) == base_sum + 9 * int(bases[i]), label + " zero adds nine times base at %d" % i)
		var t2: Array = E.toggle_flag(t1, i)
		check(bool(t2[i]) == false, label + " double toggle off at %d" % i)
		check(E.current_total(page, t2) == base_sum, label + " double toggle restores total at %d" % i)
	# Brute force every legal zero subset and compare against the pure engine.
	var win_count := 0
	var win_mask := -1
	var status_matches := 0
	var total_matches := 0
	for mask in range(1 << n):
		var flags: Array = _flags_for(mask, n)
		var manual := 0
		for i in range(n):
			manual += int(bases[i]) * (10 if bool(flags[i]) else 1)
		var eng: int = E.current_total(page, flags)
		if eng == manual:
			total_matches += 1
		check(eng == manual, label + " engine total matches manual mask %d" % mask)
		if E.is_solved(page, flags) == (manual == target):
			status_matches += 1
		check(E.is_solved(page, flags) == (manual == target), label + " is_solved mask %d" % mask)
		if manual == target:
			win_count += 1
			win_mask = mask
	check(total_matches == (1 << n), label + " every mask total matched")
	check(status_matches == (1 << n), label + " every mask status matched")
	check(win_count == 1, label + " exactly one zero subset reaches target")
	if win_mask >= 0:
		var winner: Array = _flags_for(win_mask, n)
		check(E.matches_solution(page, winner), label + " brute-force winner equals stored solution")
		check(E.count_on(winner) == par, label + " winner count equals par")
		check(E.correct_flags(page) == winner, label + " correct_flags equals winner")
	# Removing any correct zero leaves the page short; adding any wrong zero leaves it over.
	for i in range(n):
		var flipped: Array = correct.duplicate()
		flipped[i] = not bool(flipped[i])
		if bool(correct[i]):
			check(E.gap(page, flipped) > 0, label + " removing correct zero leaves page short %d" % i)
		else:
			check(E.gap(page, flipped) < 0, label + " adding wrong zero leaves page over %d" % i)
		check(not E.is_solved(page, flipped), label + " one-bit damage unsolved %d" % i)
	# Hint points at the first mismatch for a few deterministic partial states.
	for k in range(mini(n, 4)):
		var partial: Array = correct.duplicate()
		partial[k] = not bool(partial[k])
		for j in range(k):
			partial[j] = correct[j]
		var hi: int = E.hint_index(page, partial)
		check(hi == k, label + " hint first mismatch at %d" % k)
		check(E.toggle_flag(partial, hi) == correct, label + " toggling hint fixes state %d" % k)
	# Rating thresholds.
	check(E.rating_for(par, par) == E.RATING_CLEAN, label + " rating clean at par")
	check(E.rating_for(par + 1, par) == E.RATING_STEADY, label + " rating steady par+1")
	check(E.rating_for(par + 4, par) == E.RATING_STEADY, label + " rating steady par+4")
	check(E.rating_for(par + 5, par) == E.RATING_LATE, label + " rating late par+5")
	check(E.rating_for(budget, par) == E.RATING_LATE, label + " rating late at budget")
	check(E.rating_rank(E.RATING_CLEAN) == 3 and E.rating_rank(E.RATING_STEADY) == 2
		and E.rating_rank(E.RATING_LATE) == 1 and E.rating_rank("") == 0, label + " rating ranks")
	return {"n": n, "par": par}


func _initialize() -> void:
	var f := FileAccess.open(DATA_PATH, FileAccess.READ)
	if f == null:
		check(false, "levels.json exists")
		_finish()
		return
	var raw := f.get_as_text()
	var data = JSON.parse_string(raw)
	check(typeof(data) == TYPE_DICTIONARY, "data is dictionary")
	if typeof(data) != TYPE_DICTIONARY:
		_finish()
		return
	var chapters: Array = data.get("chapters", [])
	var notes: Array = data.get("notes", [])
	var levels: Array = data.get("levels", [])
	var daily: Array = data.get("daily", [])
	check(chapters.size() == 6, "six chapters")
	check(notes.size() == 8, "eight notes")
	check(levels.size() == 90, "ninety campaign pages")
	check(daily.size() == 366, "366 daily pages")
	check(typeof(data.get("meta")) == TYPE_DICTIONARY, "meta present")
	# Note shape and reachability.
	var note_ids := {}
	for i in range(notes.size()):
		var nd: Dictionary = notes[i]
		var nid := str(nd.get("id", ""))
		check(nid != "" and not note_ids.has(nid), "note id unique %d" % i)
		note_ids[nid] = true
		check(str(nd.get("title", "")).length() >= 4, "note title %d" % i)
		check(str(nd.get("body", "")).length() >= 100, "note body %d" % i)
		check(int(nd.get("unlock_page", -1)) >= 0 and int(nd.get("unlock_page", -1)) < 90, "note unlock page %d" % i)
	# Chapter distribution, ids, names, notes.
	var per_ch := [0, 0, 0, 0, 0, 0]
	var note_refs := {}
	var sizes := {}
	var pars := {}
	for i in range(levels.size()):
		var lv: Dictionary = levels[i]
		check(int(lv.get("id", -1)) == i, "campaign id order %d" % i)
		var ch := int(lv.get("chapter", -1))
		check(ch >= 0 and ch < 6, "campaign chapter range %d" % i)
		if ch >= 0 and ch < 6:
			per_ch[ch] += 1
		check(int(lv.get("slot", -1)) >= 0 and int(lv.get("slot", -1)) < 15, "campaign slot range %d" % i)
		check(str(lv.get("name", "")).strip_edges().length() >= 4, "campaign name %d" % i)
		var ndm := str(lv.get("note", ""))
		if ndm != "":
			note_refs[ndm] = true
			check(note_ids.has(ndm), "campaign note exists %d" % i)
		var info := _check_page(lv, "campaign %d" % i)
		sizes[int(info["n"])] = int(sizes.get(int(info["n"]), 0)) + 1
		pars[int(info["par"])] = int(pars.get(int(info["par"]), 0)) + 1
	for c in range(6):
		check(per_ch[c] == 15, "chapter %d has 15 pages" % c)
	check(note_refs.size() == 8, "all eight notes referenced by campaign")
	for nid in note_ids.keys():
		check(note_refs.has(nid), "note reachable: " + str(nid))
	# Daily coverage and validation.
	var seen_keys := {}
	for dd in daily:
		var d: Dictionary = dd
		var key := str(d.get("key", ""))
		check(key.length() == 5 and key.substr(2, 1) == "-", "daily key shape " + key)
		check(not seen_keys.has(key), "daily key unique " + key)
		seen_keys[key] = true
		_check_page(d, "daily " + key)
	check(seen_keys.has("02-29"), "daily includes leap day")
	check(seen_keys.has("01-01") and seen_keys.has("12-31"), "daily spans Jan to Dec")
	# Sample ordering invariants.
	var sample: Dictionary = levels[0]
	check(E.first_unsolved(levels, {}) == 0, "first unsolved empty is zero")
	check(E.first_unsolved_in_chapter(levels, {}, 2) == 30, "first unsolved chapter 2 is page 30")
	var solved_map := {"0": true, "1": true, "2": true, "3": true, "4": true, "5": true}
	check(E.first_unsolved_in_chapter(levels, solved_map, 0) == 6, "first unsolved chapter 0 skips solved")
	check(E.count_solved(levels, solved_map) == 6, "count solved")
	check(E.level_by_id(levels, 45) == 45, "level_by_id finds 45")
	check(E.level_by_id(levels, 900) == -1, "level_by_id missing returns minus one")
	var seen_map := {}
	for k in range(8):
		seen_map[str(notes[k].get("id", ""))] = true
	check(E.count_seen_notes(notes, seen_map) == 8, "count seen notes")
	check(E.count_seen_notes(notes, {}) == 0, "count seen notes empty")
	# First page is the designed teaching example: [12, 7, 6] -> target 133 by zeroing 12.
	check(int(E.entry_base(sample, 0)) == 12 and int(E.entry_base(sample, 1)) == 7 and int(E.entry_base(sample, 2)) == 6, "page 1 bases")
	check(int(sample.get("target", 0)) == 133, "page 1 target 133")
	check(E.correct_flags(sample) == [true, false, false], "page 1 solution only COAL")
	_finish()