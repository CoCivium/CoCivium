// When should a program stop and ask? The same rule as hold.lisp and hold.py.   node hold.js
const RULE = [["ask-a-person", (bad, undo, n) => bad === "real-harm", "a mistake could do real harm"],
  ["ask-a-person", (bad, undo, n) => !undo, "it cannot be undone"],
  ["a-few-first", (bad, undo, n) => bad === "a-nuisance" && n > 100, "a small mistake, made for many, is a big one"],
  ["go-ahead", () => true, "a mistake would hardly matter, or would touch very few"]];
const decide = (...x) => RULE.find(([, fits]) => fits(...x));
for (const bad of ["nothing-much", "a-nuisance", "real-harm"]) for (const undo of [true, false]) for (const n of [1, 100, 101, 2000000]) console.log(bad, undo ? "yes" : "no", n, decide(bad, undo, n)[0]);
