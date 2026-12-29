# PassGuard

This is my week 1 project for the SkillMe cybersecurity internship. It is a python program that checks if your password is weak, medium or strong, and tells you what to add to make it better.

## What it checks
- length
- small letters
- capital letters
- numbers
- symbols

## How to run
```
python passguard.py
```
When you type the password it won't show on screen. That is normal.

## One problem with it
It only checks the rules. So something like `Password123!` shows as strong even though anyone can guess it.

## Legal and ethical note
Scanning or attacking systems that you don't own or don't have written permission to test is illegal. This project only runs on my own machine and is for learning.

## Note
Don't scan or attack any system that is not yours or without written permission, it is illegal. I made this only for learning and run it on my own laptop.

## Week 2 updates
- shows entropy in bits
- catches common words, sequences, repeated characters and years
- run tests with `python -m pytest`

My common password list is small, so it won't catch every weak word.