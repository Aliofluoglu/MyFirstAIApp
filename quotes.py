#!/usr/bin/env python3
"""
A simple script that prints a random inspirational quote.
"""

import random

QUOTES = [
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
    "It is during our darkest moments that we must focus to see the light. - Aristotle",
    "The only impossible journey is the one you never begin. - Tony Robbins",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
    "What lies behind us and what lies before us are tiny matters compared to what lies within us. - Ralph Waldo Emerson",
    "Your time is limited, don't waste it living someone else's life. - Steve Jobs",
    "The best time to plant a tree was 20 years ago. The second best time is now. - Chinese Proverb",
    "You are never too old to set another goal or to dream a new dream. - C.S. Lewis"
]

def main():
    """Print a random inspirational quote."""
    quote = random.choice(QUOTES)
    print("\n✨ Today's Inspiration ✨")
    print(f"\n{quote}\n")

if __name__ == "__main__":
    main()
