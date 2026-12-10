## My Algorithm for Advent of Code, Day 8, Part 2

We cannot solve Part 2 the same way we solved Part 1, because the size of
the working string would be too large for memory.

As before, if we *were* to actually generate the entire working string,
then the number of number of iterations needed to create a working string
long enough to contain the password is roughly equal to the square root
of **twice** the length of such a string.  This is because the substrings
which repeatedly get reversed and concatenated onto the working string
keep growing linearly, and we know that
```
sum(k from k=1..N) = N*(N+1)/2.
````

Specifically, after N iterations, the working string will have a length
of `|seed|+(N*(N+1)/2)`, where `|seed|` is the seed length.  But one important
question is whether or not this is long enough to contain the entire
password.  It may be the case that it is long enough for the password to
begin, but not long enough to fully contain it.

So we want to find a value for `N` which would work if we actually
created a working string long enough to fully contain the password.

Let:

- SEED = |seed|
- START = password_start value
- CHARS = password length
- N = iterations so far
- W = length of working string

```
# Determining N:

Loop over increasing N values:
    W = SEED + N(N+1)/2
    if W >= START
        # The working string is large enough for the password to begin.
        # But the password will end at position START+CHARS-1. Is W large
        # large enough to fully contain the password?
        if W >= START+CHARS-1
            # OK, password fully contained, so we have our N value
            break out of loop
```

If we start this loop from `N=1` it can take far more time than is
necessary to obtain the correct value of `N` to solve the problem.
It's more efficient to start the loop from a value such
as `int(sqrt(2*START-CHARS)) - 1` so that it only takes a few iterations
of the loop to get the correct value of `N`.

Once we know the value of `N`, we know that the most recent substring
which was reversed and concatenated onto the working string had a
length of `N`, and that before it was reversed and glued onto the end
of the working string, that substring began at position `N` in the
working string.

For example, if the seed were '12345', the working string would grow as
```
iter k  :  working string
----------------------------------------------------------------------
 k = 0   :  (1)(2  3  4  5)
 k = 1   :   1 (2  3) 4  5 [1]
 k = 2   :   1  2 (3  4  5) 1 [3  2]
 k = 3   :   1  2  3 (4  5  1  3) 2 [5  4  3]
 k = 4   :   1  2  3  4 (5  1  3  2  5) 4  3 [3  1  5  4]
 k = 5   :   1  2  3  4  5 (1  3  2  5  4  3) 3  1  5  4 [5  2  3  1  5]
 
 k = N-1 :   (N-1 characters)(N characters)(...gap...)(N-1 characters)
 k = N   :   (N characters)(N+1 characters)(...gap...)(N characters)
```

So, while it is true that performing `N` iterations on the working
string will, in principle, eventually produce a sequence of characters
containing the password near the *end* of that string, we don't actually
need to generate this entire working string to be able to capture the
password.  Rather, we only need to generate the working string up to a
length that will contain the substring which gets reversed and pasted
onto the working string in the final Nth iteration.

A little inspection reveals that once the working string reaches a
length of `2N-1`, then enough characters have been generated to create
the final substring which gets reversed and concatenated onto the
working string in the final iteration.

So given `N`, what now have to do is the following:
1. Figure out the minimum number of iterations we must perform so that
   the working string reaches a minimum length of `2N-1`.
2. Create the working string based on the answer to \#1
3. Extract the substring of length `N-1` which begins at position `N`.
4. Reverse this substring
5. If the password is completely contained in this reversed substring
   then we figure out where it begins based on what we know already,
   and extract it.
6. If the password is split over multiple concatenated reversed
   substrings, then create a temporary string made up of as many
   reversed substrings as are needed, figure out where the password
   begins inside of it, and extract it.
---
For step \#1, we first reason that at iteration `k`, we want the
working string to have a size of at least `2N+1`.  This means that
```
SEED + k(k+1)/2     >=  2N + 1  or
SEED + ((k+1)^2)/2  >   2N + 1
           (k+1)^2  >   2(2N + 1 - SEED)
```
So `k > SQRT(2(2N + 1 - SEED)) - 1`

Thus, if we do `k = INT(SQRT(2(2N + 1 - SEED)))` iterations, our
working string will be long enough to produce the substring we require.

So for a situation where `SEED = 5`, `START = 100,000,000,000,060`, and
`CHARS = 8`, the value of `N` would be `14,142,136`, and the minimum
number of iterations `k` we would have to perform to create a useful
working string would be `7,521`.  This would result in a working string
having a length of `28,286,486` characters.  The substring of interest
would begin at `14,142,136` and have a length of `14,142,136` characters.
Note that the location of the end of the substring of interest would be
`2*14,142,135 - 1 = 28,284,271` confirming that the working string is
long enough to contain the substring which contains the password.
