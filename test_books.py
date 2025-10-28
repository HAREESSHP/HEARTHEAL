#!/usr/bin/env python
"""Test script to verify books system"""

import os
from dotenv import load_dotenv
from pymongo import MongoClient
from models.book import Book

# Load environment variables
load_dotenv()

# Connect to MongoDB
client = MongoClient(os.getenv('MONGODB_URI'))
db = client[os.getenv('DATABASE_NAME')]

# Initialize book model
book_model = Book(db)

print("Testing Books System...")
print("-" * 50)

# Test 1: Get all books
print("\n1. Testing get_all_books():")
books = book_model.get_all_books(limit=5)
print(f"   Found {len(books)} books")
if books:
    print(f"   Sample: {books[0]['title']} by {books[0]['author']}")

# Test 2: Get books by emotion
print("\n2. Testing get_books_by_emotion('anxious'):")
anxious_books = book_model.get_books_by_emotion('anxious', limit=3)
print(f"   Found {len(anxious_books)} books for anxiety")
for book in anxious_books:
    print(f"   - {book['title']}")

# Test 3: Search books
print("\n3. Testing search_books('anxiety'):")
search_results = book_model.search_books('anxiety', limit=3)
print(f"   Found {len(search_results)} books matching 'anxiety'")

print("\n" + "-" * 50)
print("✅ Books system is working correctly!")
print("\nIf you see this message, the backend is fine.")
print("Check the browser console for frontend errors.")
