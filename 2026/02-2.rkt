#lang racket

(require "02-1.rkt")

(define atom?
 (lambda (x)
    (and (not (pair? x)) (not (null? x)))))

(define sortProgram
   (lambda (colors program)
      (cond
         ((null? colors) (list ))
         ((append
            (extractColor (car colors) program)
            (sortProgram (cdr colors) (rember* (car colors) program)))))))

(define rember*
  (lambda (a l)
    (cond
      ((null? l) '())
      ((atom? (car l))
       (cond
         ((equal? (car l) a)
          (rember* a (cdr l)))
         (else
           (cons (car l) (rember* a (cdr l))))))
      (else
        (cons (rember* a (car l)) (rember* a (cdr l)))))))

(define colors (list #\r #\v #\b #\g #\y #\o))

(define extractColor
   (lambda (color program)
      (cond
         ((null? program) (list ))
         ((equal? color (car program))
            (cons color (extractColor color (cdr program))))
         (else
            (extractColor color (cdr program))))))

(define sort (sortProgram colors program))

(distance (cdr waypoints) sort)