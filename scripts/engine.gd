extends RefCounted
## Pure rules for Compile Errors: The Extra Zero.
## A ledger page lists positive whole-pound amounts. Each amount may carry one
## appended zero, which multiplies it by ten. The printed target is reached
## when the toggled amounts add up to it. Every stored page has one solution.

const RATING_CLEAN := "CLEAN ENTRY"
const RATING_STEADY := "STEADY ENTRY"
const RATING_LATE := "LATE ENTRY"


static func entry_count(level: Dictionary) -> int:
	return level.get("entries", []).size()


static func entry_base(level: Dictionary, idx: int) -> int:
	var entries: Array = level.get("entries", [])
	if idx < 0 or idx >= entries.size():
		return 0
	return int((entries[idx] as Dictionary).get("base", 0))


static func base_total(level: Dictionary) -> int:
	var total := 0
	for e in level.get("entries", []):
		total += int((e as Dictionary).get("base", 0))
	return total


static func value_of(entry: Dictionary, zeroed: bool) -> int:
	var base := int(entry.get("base", 0))
	return base * 10 if zeroed else base


static func zero_flags(level: Dictionary) -> Array:
	var out: Array = []
	out.resize(entry_count(level))
	for i in range(out.size()):
		out[i] = false
	return out


static func correct_flags(level: Dictionary) -> Array:
	var out: Array = []
	out.resize(entry_count(level))
	for i in range(out.size()):
		out[i] = false
	for s in level.get("solution", []):
		var idx := int(s)
		if idx >= 0 and idx < out.size():
			out[idx] = true
	return out


static func normalize_flags(level: Dictionary, flags: Array) -> Array:
	var out: Array = []
	out.resize(entry_count(level))
	for i in range(out.size()):
		out[i] = bool(flags[i]) if i < flags.size() else false
	return out


static func toggle_flag(flags: Array, idx: int) -> Array:
	var out: Array = []
	for f in flags:
		out.append(bool(f))
	if idx >= 0 and idx < out.size():
		out[idx] = not bool(out[idx])
	return out


static func count_on(flags: Array) -> int:
	var k := 0
	for f in flags:
		if bool(f):
			k += 1
	return k


static func current_total(level: Dictionary, flags: Array) -> int:
	var total := 0
	var entries: Array = level.get("entries", [])
	for i in range(entries.size()):
		var on: bool = bool(flags[i]) if i < flags.size() else false
		total += value_of(entries[i], on)
	return total


static func target_total(level: Dictionary) -> int:
	return int(level.get("target", 0))


static func gap(level: Dictionary, flags: Array) -> int:
	return target_total(level) - current_total(level, flags)


static func is_solved(level: Dictionary, flags: Array) -> bool:
	if flags.size() != entry_count(level):
		return false
	return current_total(level, flags) == target_total(level)


static func matches_solution(level: Dictionary, flags: Array) -> bool:
	var correct := correct_flags(level)
	if flags.size() != correct.size():
		return false
	for i in range(correct.size()):
		if bool(flags[i]) != bool(correct[i]):
			return false
	return true


static func hint_index(level: Dictionary, flags: Array) -> int:
	var correct := correct_flags(level)
	for i in range(correct.size()):
		var on: bool = bool(flags[i]) if i < flags.size() else false
		if on != bool(correct[i]):
			return i
	return -1


static func rating_for(turns: int, par: int) -> String:
	if turns <= par:
		return RATING_CLEAN
	if turns <= par + 4:
		return RATING_STEADY
	return RATING_LATE


static func rating_rank(r: String) -> int:
	if r == RATING_CLEAN:
		return 3
	if r == RATING_STEADY:
		return 2
	if r == RATING_LATE:
		return 1
	return 0


static func first_unsolved(levels: Array, solved: Dictionary) -> int:
	for i in range(levels.size()):
		var lv: Dictionary = levels[i]
		if not bool(solved.get(str(int(lv.get("id", i))), false)):
			return i
	return 0


static func first_unsolved_in_chapter(levels: Array, solved: Dictionary, chapter: int) -> int:
	var first_in_ch := -1
	for i in range(levels.size()):
		var lv: Dictionary = levels[i]
		if int(lv.get("chapter", -1)) != chapter:
			continue
		if first_in_ch < 0:
			first_in_ch = i
		if not bool(solved.get(str(int(lv.get("id", i))), false)):
			return i
	return first_in_ch if first_in_ch >= 0 else 0


static func count_solved(levels: Array, solved: Dictionary) -> int:
	var n := 0
	for lv in levels:
		if bool(solved.get(str(int((lv as Dictionary).get("id", -1))), false)):
			n += 1
	return n


static func count_seen_notes(notes: Array, seen: Dictionary) -> int:
	var n := 0
	for note in notes:
		if bool(seen.get(str((note as Dictionary).get("id", "")), false)):
			n += 1
	return n


static func level_by_id(levels: Array, id: int) -> int:
	for i in range(levels.size()):
		if int((levels[i] as Dictionary).get("id", -1)) == id:
			return i
	return -1