#lang racket

(provide (all-defined-out))

(define distance
   (lambda (waypoints program)
      (cond
         ((null? program) 0)
         ((equal? (car waypoints) (car program))
            (+ 1 (distance (cdr waypoints) (cdr program))))
         (else
            (+ 1 (distance (cdr waypoints) program))))))

(define getWaypoints
   (lambda (len)
      (cond
         ((equal? len 0) (list ))
         (else
            (cons "roygbv" (getWaypoints (- len 1)))))))

(define program (string->list (file->string "02.in")))

(define waypoints (string->list (string-join (getWaypoints (length program)) "")))

(distance (cdr waypoints) program)