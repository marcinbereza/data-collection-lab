### Exercise 2.1
Write a server that will recive GET requests to adress:
- `/` - return the content: `Welcome to my server`.
- `/fib?n=<number>` - returns the conent being the $n$th Fibonacci number.
- `/gcd?a=<number>&b=<number>` - return the greatest common divisor of $a$ and $b$.

In other cases, it returns the content `Not Found` and status code `404`.

The response content shoud be return in UTF-8 format.