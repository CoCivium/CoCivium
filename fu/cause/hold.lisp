;;; When should a program stop and ask?   sbcl --script hold.lisp
;;; The rule is a list. The program reads it to act, and reads the same list to say why. In Lisp a program can look at itself, which is why it suits a rule that people must be able to question.
(defparameter *rule*
  '((ask-a-person  (eq bad 'real-harm)                     "a mistake could do real harm")
    (ask-a-person  (not undo)                              "it cannot be undone")
    (a-few-first   (and (eq bad 'a-nuisance) (> n 100))    "a small mistake, made for many, is a big one")
    (go-ahead      t                                       "a mistake would hardly matter, or would touch very few")))

(defun decide (bad undo n)
  "The first line of the rule that fits: what to do, and why."
  (loop for (act when why) in *rule*
        when (funcall (compile nil `(lambda (bad undo n) (declare (ignorable bad undo n)) ,when)) bad undo n)
          return (values act why)))

(dolist (bad '(nothing-much a-nuisance real-harm))
  (dolist (undo '(t nil))
    (dolist (n '(1 100 101 2000000))
      (format t "~(~a ~a ~a ~a~)~%" bad (if undo 'yes 'no) n (decide bad undo n)))))
