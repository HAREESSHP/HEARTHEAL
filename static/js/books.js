// Books page functionality
let currentEmotion = 'all';
let currentCategory = 'all';
let allBooks = [];
let pageLoaded = false;

// Load books on page load
document.addEventListener('DOMContentLoaded', () => {
    if (pageLoaded) return; // Prevent multiple loads
    pageLoaded = true;
    
    // Check if we have a token
    if (!HeartHeal.getToken()) {
        window.location.href = '/login';
        return;
    }
    
    loadBooks();
});

// Load books
async function loadBooks() {
    const grid = document.getElementById('booksGrid');
    grid.innerHTML = '<div class="spinner"></div>';
    
    try {
        const data = await HeartHeal.apiRequest('/books/all?limit=100');
        allBooks = data.books;
        
        if (!allBooks || allBooks.length === 0) {
            grid.innerHTML = `
                <div class="empty-state" style="grid-column: 1 / -1;">
                    <div class="empty-state-icon">📚</div>
                    <h3>No books available yet</h3>
                    <p>Books will be loaded automatically</p>
                </div>
            `;
            return;
        }
        
        displayBooks(allBooks);
    } catch (error) {
        console.error('Error loading books:', error);
        
        // Don't show error if it's unauthorized (already redirecting)
        if (error.message === 'Unauthorized') {
            return;
        }
        
        grid.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">📚</div>
                <h3>Unable to load books</h3>
                <p>${error.message || 'Please try again later'}</p>
                <button class="btn btn-primary" onclick="loadBooks()" style="margin-top: 20px;">
                    🔄 Retry
                </button>
            </div>
        `;
    }
}

// Filter by emotion
async function filterByEmotion(emotion) {
    currentEmotion = emotion;
    
    // Update active button
    document.querySelectorAll('.emotion-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.getAttribute('data-emotion') === emotion) {
            btn.classList.add('active');
        }
    });
    
    // Update section title
    const titles = {
        'all': 'All Books',
        'anxious': 'Books for Anxiety',
        'sad': 'Books for Sadness',
        'stressed': 'Books for Stress',
        'happy': 'Books for Happiness',
        'hopeful': 'Books for Hope',
        'neutral': 'Mindfulness & Balance'
    };
    document.getElementById('sectionTitle').textContent = titles[emotion] || 'Recommended for You';
    
    if (emotion === 'all') {
        displayBooks(allBooks);
    } else {
        try {
            const data = await HeartHeal.apiRequest(`/books/by-emotion/${emotion}`);
            displayBooks(data.books);
        } catch (error) {
            HeartHeal.showError('Failed to load books for this emotion');
        }
    }
}

// Filter by category
function filterByCategory(category) {
    currentCategory = category;
    
    // Update active button
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.getAttribute('data-category') === category) {
            btn.classList.add('active');
        }
    });
    
    if (category === 'all') {
        displayBooks(allBooks);
    } else {
        const filtered = allBooks.filter(book => book.category === category);
        displayBooks(filtered);
    }
}

// Search books
async function searchBooks() {
    const query = document.getElementById('searchInput').value.trim();
    
    if (!query) {
        loadBooks();
        return;
    }
    
    try {
        const data = await HeartHeal.apiRequest(`/books/search?q=${encodeURIComponent(query)}`);
        displayBooks(data.books);
        document.getElementById('sectionTitle').textContent = `Search Results for "${query}"`;
    } catch (error) {
        HeartHeal.showError('Search failed');
    }
}

// Handle search key press
function handleSearchKeyPress(event) {
    if (event.key === 'Enter') {
        searchBooks();
    }
}

// Display books
function displayBooks(books) {
    const grid = document.getElementById('booksGrid');
    
    if (books.length === 0) {
        grid.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">📚</div>
                <h3>No books found</h3>
                <p>Try adjusting your filters or search terms</p>
            </div>
        `;
        return;
    }
    
    grid.innerHTML = books.map(book => {
        // Generate color based on emotion
        const emotionColors = {
            'anxious': 'linear-gradient(135deg, #87CEEB, #4682B4)',
            'sad': 'linear-gradient(135deg, #DDA0DD, #9370DB)',
            'stressed': 'linear-gradient(135deg, #FFA07A, #FF6347)',
            'happy': 'linear-gradient(135deg, #FFD700, #FFA500)',
            'hopeful': 'linear-gradient(135deg, #90EE90, #32CD32)',
            'neutral': 'linear-gradient(135deg, #B0C4DE, #778899)'
        };
        const bgColor = emotionColors[book.emotion] || 'linear-gradient(135deg, #FFB6C1, #FF69B4)';
        
        return `
        <div class="book-card" onclick="showBookDetail('${book.id}')">
            <div class="book-cover" style="background: ${bgColor}; display: flex; align-items: center; justify-content: center; flex-direction: column; padding: 20px; text-align: center;">
                <div style="font-size: 3rem; margin-bottom: 10px;">📚</div>
                <div style="color: white; font-weight: 600; font-size: 1.1rem; text-shadow: 0 2px 4px rgba(0,0,0,0.3);">${book.title}</div>
            </div>
            <div class="book-info">
                <div class="book-title">${book.title}</div>
                <div class="book-author">by ${book.author}</div>
                <div class="book-rating">
                    <span class="stars">${getStars(book.rating)}</span>
                    <span style="color: #666; font-size: 0.9rem;">${book.rating}</span>
                </div>
                <div class="book-tags">
                    ${book.tags.slice(0, 3).map(tag => `<span class="book-tag">${tag}</span>`).join('')}
                </div>
                <div class="book-actions" onclick="event.stopPropagation()">
                    <button class="book-btn book-btn-primary" onclick="readBook('${book.id}')">
                        📖 Read Now
                    </button>
                    <button class="book-btn book-btn-secondary" onclick="addToReadingList('${book.id}', 'wishlist')">
                        ⭐ Save for Later
                    </button>
                </div>
            </div>
        </div>
    `;
    }).join('');
}

// Get star rating
function getStars(rating) {
    const fullStars = Math.floor(rating);
    const halfStar = rating % 1 >= 0.5 ? 1 : 0;
    const emptyStars = 5 - fullStars - halfStar;
    
    return '⭐'.repeat(fullStars) + 
           (halfStar ? '✨' : '') + 
           '☆'.repeat(emptyStars);
}

// Read book - Opens book reader
function readBook(bookId) {
    const book = allBooks.find(b => b.id === bookId);
    if (!book) return;
    
    const content = document.getElementById('bookDetailContent');
    
    // Generate sample book content based on the book's description and topic
    const bookContent = generateBookContent(book);
    
    content.innerHTML = `
        <div style="max-height: 70vh; overflow-y: auto; padding: 20px;">
            <h2 style="color: #FF69B4; margin-bottom: 10px;">${book.title}</h2>
            <p style="color: #666; font-size: 1.1rem; margin-bottom: 20px;">by ${book.author}</p>
            
            <div style="border-top: 2px solid #FFB6C1; padding-top: 20px; margin-top: 20px;">
                <h3 style="color: #333; margin-bottom: 15px;">📖 Book Summary & Key Insights</h3>
                <div style="line-height: 1.8; color: #444; text-align: justify;">
                    ${bookContent}
                </div>
            </div>
            
            <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; margin-top: 30px;">
                <h4 style="color: #FF69B4; margin-bottom: 10px;">💡 Key Takeaways</h4>
                <ul style="line-height: 2; color: #555;">
                    ${generateKeyTakeaways(book)}
                </ul>
            </div>
            
            <div style="text-align: center; margin-top: 30px; padding: 20px; background: linear-gradient(135deg, #fff5f7, #ffffff); border-radius: 10px;">
                <p style="color: #666; margin-bottom: 15px;">📚 Want to read the full book?</p>
                <p style="font-size: 0.9rem; color: #999;">This is a summary. Find the complete book at your local library or bookstore.</p>
            </div>
        </div>
    `;
    
    document.getElementById('modalBookTitle').textContent = book.title;
    HeartHeal.openModal('bookDetailModal');
    
    // Add to reading history
    addToReadingList(bookId, 'reading');
}

// Generate book content based on book details
function generateBookContent(book) {
    const contentMap = {
        'anxious': `
            <p><strong>Understanding Anxiety:</strong> This book provides comprehensive insights into managing anxiety and panic. The author explains that anxiety is a natural response, but when it becomes overwhelming, it requires attention and care.</p>
            
            <p><strong>Practical Techniques:</strong> Learn evidence-based methods including:</p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Deep breathing exercises to calm your nervous system</li>
                <li>Progressive muscle relaxation techniques</li>
                <li>Cognitive restructuring to challenge anxious thoughts</li>
                <li>Exposure therapy principles for facing fears gradually</li>
            </ul>
            
            <p><strong>Daily Practices:</strong> The book emphasizes the importance of consistent practice. Small daily actions compound into significant improvements over time. Mindfulness, regular exercise, and proper sleep hygiene are foundational elements.</p>
            
            <p><strong>Building Resilience:</strong> You'll learn how to build emotional resilience and develop a toolkit of coping strategies that work for you. Remember, healing is not linear, and every small step forward counts.</p>
        `,
        'sad': `
            <p><strong>Understanding Depression:</strong> This book offers a compassionate exploration of depression and provides scientifically-proven strategies for recovery. Depression is not a weakness—it's a medical condition that can be treated.</p>
            
            <p><strong>Cognitive Behavioral Therapy (CBT):</strong> Learn how your thoughts influence your feelings and behaviors. The book teaches you to:</p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Identify negative thought patterns</li>
                <li>Challenge distorted thinking</li>
                <li>Replace harmful thoughts with balanced ones</li>
                <li>Take action even when you don't feel like it</li>
            </ul>
            
            <p><strong>Self-Compassion:</strong> One of the most powerful tools is learning to be kind to yourself. The book guides you through self-compassion exercises and helps you develop a more supportive inner voice.</p>
            
            <p><strong>Hope and Recovery:</strong> Real stories of recovery remind you that healing is possible. With the right tools, support, and persistence, you can overcome depression and rediscover joy in life.</p>
        `,
        'stressed': `
            <p><strong>Understanding Stress:</strong> This book explains the science of stress and its impact on your body and mind. While some stress is normal, chronic stress requires management strategies.</p>
            
            <p><strong>Stress Reduction Techniques:</strong> Discover practical methods including:</p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Time management and prioritization</li>
                <li>Setting healthy boundaries</li>
                <li>Mindfulness meditation practices</li>
                <li>Physical exercise for stress relief</li>
            </ul>
            
            <p><strong>Work-Life Balance:</strong> Learn to create sustainable routines that honor both your responsibilities and your need for rest and rejuvenation.</p>
            
            <p><strong>Long-term Wellness:</strong> The book provides strategies for building a lifestyle that naturally reduces stress and promotes overall well-being.</p>
        `,
        'happy': `
            <p><strong>The Science of Happiness:</strong> This book explores what truly makes us happy and how to cultivate lasting joy. Happiness is not just about feeling good—it's about living a meaningful life.</p>
            
            <p><strong>Practical Happiness Strategies:</strong></p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Gratitude practices that rewire your brain</li>
                <li>Building strong relationships and connections</li>
                <li>Finding purpose and meaning in daily life</li>
                <li>Celebrating small wins and progress</li>
            </ul>
            
            <p><strong>Sustainable Joy:</strong> Learn the difference between fleeting pleasure and deep, lasting contentment. The book guides you in creating habits that support genuine happiness.</p>
        `,
        'hopeful': `
            <p><strong>Finding Meaning:</strong> This transformative book explores how to find purpose even in difficult circumstances. It teaches that we always have the freedom to choose our attitude and response.</p>
            
            <p><strong>Building Hope:</strong> Learn practical strategies for:</p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Setting meaningful goals</li>
                <li>Finding purpose in challenges</li>
                <li>Developing resilience and grit</li>
                <li>Connecting with something larger than yourself</li>
            </ul>
            
            <p><strong>Personal Growth:</strong> The book emphasizes that growth often comes through adversity. Every challenge is an opportunity to become stronger and more compassionate.</p>
        `,
        'neutral': `
            <p><strong>The Power of Presence:</strong> This book teaches the art of living in the present moment. Most of our suffering comes from dwelling on the past or worrying about the future.</p>
            
            <p><strong>Mindfulness Practices:</strong></p>
            <ul style="margin: 15px 0; padding-left: 20px;">
                <li>Meditation techniques for beginners</li>
                <li>Bringing awareness to daily activities</li>
                <li>Observing thoughts without judgment</li>
                <li>Finding peace in the present moment</li>
            </ul>
            
            <p><strong>Inner Peace:</strong> Learn to quiet the mind and find stillness within. The book provides a roadmap for developing a consistent mindfulness practice.</p>
        `
    };
    
    return contentMap[book.emotion] || contentMap['neutral'];
}

// Generate key takeaways
function generateKeyTakeaways(book) {
    const takeawaysMap = {
        'anxious': `
            <li>Anxiety is manageable with the right tools and techniques</li>
            <li>Breathing exercises can immediately calm your nervous system</li>
            <li>Gradual exposure to fears reduces their power over time</li>
            <li>Self-compassion is essential in the healing journey</li>
        `,
        'sad': `
            <li>Depression is treatable and recovery is possible</li>
            <li>Your thoughts significantly influence your emotions</li>
            <li>Taking action, even small steps, creates positive momentum</li>
            <li>Self-compassion accelerates healing</li>
        `,
        'stressed': `
            <li>Chronic stress requires active management strategies</li>
            <li>Setting boundaries protects your mental health</li>
            <li>Regular self-care is essential, not selfish</li>
            <li>Balance is key to sustainable productivity</li>
        `,
        'happy': `
            <li>Happiness is a skill that can be developed</li>
            <li>Gratitude rewires your brain for positivity</li>
            <li>Strong relationships are fundamental to well-being</li>
            <li>Purpose and meaning create lasting joy</li>
        `,
        'hopeful': `
            <li>You can find meaning even in difficult circumstances</li>
            <li>Your attitude is always within your control</li>
            <li>Challenges are opportunities for growth</li>
            <li>Hope is a choice you can make every day</li>
        `,
        'neutral': `
            <li>The present moment is all we truly have</li>
            <li>Mindfulness reduces stress and increases peace</li>
            <li>Thoughts are not facts—observe them without judgment</li>
            <li>Inner peace is available in every moment</li>
        `
    };
    
    return takeawaysMap[book.emotion] || takeawaysMap['neutral'];
}

// Show book detail (info only, not reading)
async function showBookDetail(bookId) {
    const book = allBooks.find(b => b.id === bookId);
    
    if (!book) return;
    
    const content = document.getElementById('bookDetailContent');
    
    // Generate color based on emotion
    const emotionColors = {
        'anxious': 'linear-gradient(135deg, #87CEEB, #4682B4)',
        'sad': 'linear-gradient(135deg, #DDA0DD, #9370DB)',
        'stressed': 'linear-gradient(135deg, #FFA07A, #FF6347)',
        'happy': 'linear-gradient(135deg, #FFD700, #FFA500)',
        'hopeful': 'linear-gradient(135deg, #90EE90, #32CD32)',
        'neutral': 'linear-gradient(135deg, #B0C4DE, #778899)'
    };
    const bgColor = emotionColors[book.emotion] || 'linear-gradient(135deg, #FFB6C1, #FF69B4)';
    
    content.innerHTML = `
        <div style="text-align: center; margin-bottom: 20px;">
            <div style="width: 200px; height: 280px; margin: 0 auto; background: ${bgColor}; border-radius: 10px; display: flex; align-items: center; justify-content: center; flex-direction: column; padding: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);">
                <div style="font-size: 4rem; margin-bottom: 10px;">📚</div>
                <div style="color: white; font-weight: 600; text-align: center; text-shadow: 0 2px 4px rgba(0,0,0,0.3);">${book.title}</div>
            </div>
        </div>
        <h2 style="color: #FF69B4; margin-bottom: 10px; text-align: center;">${book.title}</h2>
        <p style="color: #666; font-size: 1.1rem; margin-bottom: 20px; text-align: center;">by ${book.author}</p>
        
        <div style="display: flex; gap: 20px; margin-bottom: 20px; flex-wrap: wrap; justify-content: center;">
            <div>
                <strong>Rating:</strong> ${getStars(book.rating)} ${book.rating}
            </div>
            <div>
                <strong>Pages:</strong> ${book.pages}
            </div>
            <div>
                <strong>Category:</strong> ${book.category.replace('_', ' ')}
            </div>
        </div>
        
        <div style="margin-bottom: 20px;">
            <strong style="display: block; margin-bottom: 10px;">Description:</strong>
            <p style="line-height: 1.6; color: #555;">${book.description}</p>
        </div>
        
        <div style="margin-bottom: 20px;">
            <strong style="display: block; margin-bottom: 10px;">Tags:</strong>
            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                ${book.tags.map(tag => `<span class="book-tag">${tag}</span>`).join('')}
            </div>
        </div>
        
        <div style="display: flex; gap: 10px; margin-top: 30px;">
            <button class="btn btn-primary" style="flex: 1;" onclick="readBook('${book.id}'); closeModal('bookDetailModal')">
                📖 Read Now
            </button>
            <button class="btn btn-secondary" style="flex: 1;" onclick="addToReadingList('${book.id}', 'wishlist'); closeModal('bookDetailModal')">
                ⭐ Save for Later
            </button>
        </div>
    `;
    
    document.getElementById('modalBookTitle').textContent = book.title;
    HeartHeal.openModal('bookDetailModal');
}

// Add to reading list
async function addToReadingList(bookId, status) {
    try {
        await HeartHeal.apiRequest('/books/reading-history', {
            method: 'POST',
            body: JSON.stringify({
                book_id: bookId,
                status: status
            })
        });
        
        const messages = {
            'reading': 'Added to your reading list! 📖',
            'wishlist': 'Added to your wishlist! ⭐',
            'completed': 'Marked as completed! ✅'
        };
        
        HeartHeal.showSuccess(messages[status] || 'Book added!');
    } catch (error) {
        if (error.message.includes('duplicate')) {
            HeartHeal.showError('Book already in your list');
        } else {
            HeartHeal.showError('Failed to add book');
        }
    }
}

// Get personalized recommendations
async function getPersonalizedRecommendations() {
    try {
        // Get user's current mood from dashboard or default to neutral
        const emotion = 'neutral'; // You can get this from user's latest mood entry
        
        const data = await HeartHeal.apiRequest(`/books/recommendations?emotion=${emotion}`);
        displayBooks(data.books);
        document.getElementById('sectionTitle').textContent = 'Personalized Recommendations for You';
    } catch (error) {
        console.error('Failed to load personalized recommendations:', error);
        loadBooks(); // Fallback to all books
    }
}
