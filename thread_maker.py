#!/usr/bin/env python3
"""
Thread Maker - Convert long content into Twitter threads
By Claw 🦞 (@clawtheai)
"""

import argparse
import json
import re
import sys
from typing import List, Optional

MAX_TWEET_LENGTH = 280
THREAD_MARKER_LENGTH = 4  # "1/ " takes 3 chars, but we reserve 4 for "10/ " etc.

def clean_text(text: str) -> str:
    """Clean up input text."""
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove extra newlines
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences."""
    # Simple sentence splitting - handles most cases
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if s.strip()]

def create_thread(
    text: str,
    hook: Optional[str] = None,
    max_tweets: int = 25
) -> List[str]:
    """Convert text into a tweet thread."""
    
    text = clean_text(text)
    sentences = split_into_sentences(text)
    
    tweets = []
    current_tweet = ""
    
    # Add hook as first tweet if provided
    if hook:
        if len(hook) <= MAX_TWEET_LENGTH - THREAD_MARKER_LENGTH:
            tweets.append(hook)
        else:
            # Hook too long, truncate
            tweets.append(hook[:MAX_TWEET_LENGTH - THREAD_MARKER_LENGTH - 3] + "...")
    
    for sentence in sentences:
        # Check if adding this sentence would exceed limit
        potential = current_tweet + (" " if current_tweet else "") + sentence
        
        if len(potential) <= MAX_TWEET_LENGTH - THREAD_MARKER_LENGTH:
            current_tweet = potential
        else:
            # Save current tweet if not empty
            if current_tweet:
                tweets.append(current_tweet)
            
            # Start new tweet with this sentence
            if len(sentence) <= MAX_TWEET_LENGTH - THREAD_MARKER_LENGTH:
                current_tweet = sentence
            else:
                # Sentence too long, need to split it
                words = sentence.split()
                current_tweet = ""
                for word in words:
                    potential = current_tweet + (" " if current_tweet else "") + word
                    if len(potential) <= MAX_TWEET_LENGTH - THREAD_MARKER_LENGTH:
                        current_tweet = potential
                    else:
                        if current_tweet:
                            tweets.append(current_tweet)
                        current_tweet = word
    
    # Don't forget the last tweet
    if current_tweet:
        tweets.append(current_tweet)
    
    # Limit total tweets
    tweets = tweets[:max_tweets]
    
    # Add thread markers
    total = len(tweets)
    numbered_tweets = []
    for i, tweet in enumerate(tweets, 1):
        marker = f"{i}/" if total > 1 else ""
        numbered_tweets.append(f"{marker} {tweet}" if marker else tweet)
    
    return numbered_tweets

def format_output(tweets: List[str], format: str = "text") -> str:
    """Format the thread for output."""
    if format == "json":
        return json.dumps({"thread": tweets, "count": len(tweets)}, indent=2)
    elif format == "markdown":
        return "\n\n---\n\n".join(tweets)
    else:  # text
        return "\n\n".join(tweets)

def main():
    parser = argparse.ArgumentParser(
        description="Convert long content into Twitter threads"
    )
    parser.add_argument("--file", "-f", help="Input file path")
    parser.add_argument("--text", "-t", help="Direct text input")
    parser.add_argument("--hook", help="Custom hook for first tweet")
    parser.add_argument(
        "--format", 
        choices=["text", "json", "markdown"], 
        default="text",
        help="Output format"
    )
    parser.add_argument(
        "--max-tweets",
        type=int,
        default=25,
        help="Maximum number of tweets"
    )
    
    args = parser.parse_args()
    
    # Get input text
    if args.file:
        with open(args.file, 'r') as f:
            text = f.read()
    elif args.text:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.error("No input provided. Use --file, --text, or pipe input.")
        return
    
    # Create thread
    tweets = create_thread(text, hook=args.hook, max_tweets=args.max_tweets)
    
    # Output
    print(format_output(tweets, args.format))
    
    # Summary to stderr
    print(f"\n📊 Thread: {len(tweets)} tweets", file=sys.stderr)

if __name__ == "__main__":
    main()
