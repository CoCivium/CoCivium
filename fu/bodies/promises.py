"""Six small promises, in words. KEPT: what the words cover. SILENT: what the words don't say, chosen before anything was run."""
P = {
"split_bill": ("split_bill(total, people) gets a whole number of cents and a number of people. It returns a list with one share for each person, in whole cents. The shares add up to the total exactly. No two shares differ by more than one cent. The larger shares come first.",
  [([1000, 3], [334, 333, 333]), ([10, 5], [2, 2, 2, 2, 2]), ([1, 2], [1, 0]), ([0, 3], [0, 0, 0]), ([999, 4], [250, 250, 250, 249]), ([7, 7], [1] * 7), ([5, 1], [5]), ([101, 10], [11] + [10] * 9)], [[100, 0], [-5, 2], [-10, 3]]),
"merge_times": ("merge_times(times) gets a list of pairs, each with a start and an end, as numbers. It returns a list of pairs in order of their start, where times that overlap have been joined into one.",
  [([[[1, 3], [2, 5]]], [[1, 5]]), ([[[8, 9], [1, 2]]], [[1, 2], [8, 9]]), ([[]], []), ([[[1, 10], [2, 3]]], [[1, 10]]), ([[[1, 4], [3, 6], [5, 9]]], [[1, 9]]), ([[[5, 7]]], [[5, 7]]), ([[[1, 3], [6, 8], [2, 4]]], [[1, 4], [6, 8]]), ([[[1, 2], [1, 5]]], [[1, 5]])], [[[[1, 2], [2, 3]]], [[[5, 1]]], [[[3, 3], [1, 2]]]]),
"changed": ("changed(old, new) gets two lists of words. It returns a pair of lists: first the words that are in new and not in old, in the order of new, and then the words that are in old and not in new, in the order of old.",
  [([["a", "b"], ["b", "c"]], [["c"], ["a"]]), ([[], ["x", "y"]], [["x", "y"], []]), ([["x"], []], [[], ["x"]]), ([["a"], ["a"]], [[], []]), ([["c", "b", "a"], ["z", "b", "y"]], [["z", "y"], ["c", "a"]]), ([[], []], [[], []]), ([["p", "q", "r"], ["r", "q", "p"]], [[], []]), ([["one"], ["two", "one", "three"]], [["two", "three"], []])], [[["a"], ["b", "b"]], [["a", "a"], ["a"]], [["Tea"], ["tea"]]]),
"short_title": ("short_title(text, limit) returns the text unchanged if it has at most limit characters. Otherwise it cuts the text after a whole word, with no space at the end, and adds the single character … so that the result has at most limit characters. It keeps as many whole words as will fit.",
  [(["Hello", 10], "Hello"), (["A long way home", 10], "A long…"), (["A long way home", 11], "A long way…"), (["one two three", 13], "one two three"), (["one two three", 12], "one two…"), (["ab cd", 4], "ab…"), (["", 5], ""), (["tea and cake at four", 9], "tea and…")], [["Incomprehensible", 6], ["two  spaces here", 8], ["hi there", 0]]),
"is_due": ("is_due(days, ignored) says whether a reminder may be shown again. days is how many days ago it was last shown. ignored is how often in a row the person has ignored it. After no ignoring, wait one day. Each time it was ignored, the wait doubles, but it's never longer than 30 days. Return true when the wait is over, and false before that.",
  [([1, 0], True), ([0, 0], False), ([1, 1], False), ([2, 1], True), ([7, 3], False), ([8, 3], True), ([29, 5], False), ([30, 9], True)], [[0.99, 0], [5, -1], [None, 0]]),
"initials": ("initials(name) gets a person's name and returns the first letter of each word in it, as capitals, with nothing between them.",
  [(["Ada Lovelace"], "AL"), (["ada lovelace"], "AL"), (["Mary Anne Evans"], "MAE"), (["Plato"], "P"), (["  Ada   Lovelace "], "AL"), (["ANNA k"], "AK"), (["x y z"], "XYZ"), (["Émile Zola"], "ÉZ")], [["Jean-Luc Picard"], ["Conan O'Brien"], [""]]),
}
LANG = {"Python": "def", "JavaScript": "function"}


def words(name, lang, examples):
    text, kept, _ = P[name]; import json
    show = "\nExamples:\n" + "\n".join(f"{name}({', '.join(json.dumps(a, ensure_ascii=False) for a in args)}) -> {json.dumps(want, ensure_ascii=False)}" for args, want in kept[:3]) if examples else ""
    return f"Write one {lang} function that keeps this promise.\n\n{text}{show}\n\nGive only the code, with no imports, no explanation and no examples of use."
