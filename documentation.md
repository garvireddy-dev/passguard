# My notes on PassGuard

## How it works
First it asks for the password using getpass so nobody can see it. Then it checks the length and what type of characters are there. For every type it finds, the score goes up by 1. If something is missing it adds a tip.

## Score
- 12 or more characters = 2 marks
- 8 to 11 characters = 1 mark
- small, capital, number, symbol = 1 mark each

Total is 6.

- Weak: less than 8 characters, or score 3 or less
- Strong: 12 or more characters and score 5 or more
- Medium: everything else

## What I tested
- abc123 → weak
- Hello2024 → weak ( has a year)
- Blue!Tiger_42river → strong

## Mistakes I made
- I wrote sialnum instead of isalnum.
- I mixed up the if else blocks, so some checks went missing.
- I kept pressing the run button and nothing came. I had to run it in the terminal.

## What I can add next
A list of common passwords, so easy ones get marked weak directly.

## Week 2
I added entropy, which shows in bits how hard a password is to guess. I also added checks for common words, sequences like 1234, repeated characters and years. Each one found takes away 2 marks. I wrote 9 tests with pytest.