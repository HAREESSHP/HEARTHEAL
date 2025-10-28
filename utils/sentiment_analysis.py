from textblob import TextBlob

class SentimentAnalyzer:
    def __init__(self):
        self.enabled = True
    
    def analyze_text(self, text):
        """Analyze sentiment of text
        Returns:
            dict: {
                'polarity': float (-1 to 1, negative to positive),
                'subjectivity': float (0 to 1, objective to subjective),
                'sentiment': str ('positive', 'negative', 'neutral'),
                'intensity': str ('strong', 'moderate', 'mild')
            }
        """
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            subjectivity = blob.sentiment.subjectivity
            
            # Determine sentiment category
            if polarity > 0.1:
                sentiment = 'positive'
            elif polarity < -0.1:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            # Determine intensity
            abs_polarity = abs(polarity)
            if abs_polarity > 0.5:
                intensity = 'strong'
            elif abs_polarity > 0.2:
                intensity = 'moderate'
            else:
                intensity = 'mild'
            
            return {
                'polarity': round(polarity, 3),
                'subjectivity': round(subjectivity, 3),
                'sentiment': sentiment,
                'intensity': intensity,
                'score': round((polarity + 1) * 50, 1)  # Convert to 0-100 scale
            }
            
        except Exception as e:
            print(f"Sentiment Analysis Error: {e}")
            return {
                'polarity': 0,
                'subjectivity': 0,
                'sentiment': 'neutral',
                'intensity': 'mild',
                'score': 50
            }
    
    def get_mood_from_sentiment(self, sentiment_data):
        """Convert sentiment to mood category"""
        polarity = sentiment_data['polarity']
        
        if polarity > 0.5:
            return 'happy'
        elif polarity > 0.2:
            return 'hopeful'
        elif polarity > -0.2:
            return 'neutral'
        elif polarity > -0.5:
            return 'sad'
        else:
            return 'distressed'
    
    def analyze_journal_entry(self, content):
        """Analyze journal entry and provide insights"""
        sentiment = self.analyze_text(content)
        
        # Extract key themes (simple keyword matching)
        themes = self._extract_themes(content.lower())
        
        # Generate insights
        insights = self._generate_insights(sentiment, themes)
        
        return {
            'sentiment': sentiment,
            'themes': themes,
            'insights': insights,
            'word_count': len(content.split())
        }
    
    def _extract_themes(self, text):
        """Extract themes from text"""
        theme_keywords = {
            'relationships': ['relationship', 'partner', 'friend', 'family', 'love', 'breakup'],
            'work': ['work', 'job', 'career', 'boss', 'colleague', 'office'],
            'anxiety': ['anxious', 'worry', 'nervous', 'stress', 'fear', 'panic'],
            'depression': ['sad', 'depressed', 'hopeless', 'empty', 'lonely'],
            'self_growth': ['learn', 'grow', 'improve', 'progress', 'achieve', 'goal'],
            'gratitude': ['grateful', 'thankful', 'appreciate', 'blessed', 'fortunate'],
            'health': ['health', 'exercise', 'sleep', 'tired', 'energy', 'sick']
        }
        
        detected_themes = []
        for theme, keywords in theme_keywords.items():
            if any(keyword in text for keyword in keywords):
                detected_themes.append(theme)
        
        return detected_themes
    
    def _generate_insights(self, sentiment, themes):
        """Generate insights based on sentiment and themes"""
        insights = []
        
        # Sentiment-based insights
        if sentiment['sentiment'] == 'positive':
            insights.append("Your entry reflects positive emotions. Keep nurturing these feelings! 🌟")
        elif sentiment['sentiment'] == 'negative':
            insights.append("It seems you're going through a tough time. Remember, it's okay to feel this way. 💙")
        
        # Theme-based insights
        if 'anxiety' in themes:
            insights.append("Consider trying breathing exercises or meditation to manage anxiety.")
        if 'relationships' in themes:
            insights.append("Relationships can be complex. Consider talking to someone you trust.")
        if 'self_growth' in themes:
            insights.append("Great to see you focusing on personal growth! Keep it up! 🌱")
        if 'gratitude' in themes:
            insights.append("Practicing gratitude is wonderful for mental wellbeing. 🙏")
        
        return insights if insights else ["Thank you for sharing your thoughts. Keep journaling regularly!"]
    
    def track_sentiment_trend(self, entries):
        """Analyze sentiment trend across multiple entries"""
        if not entries:
            return None
        
        sentiments = []
        for entry in entries:
            if entry.get('sentiment_score') is not None:
                sentiments.append({
                    'date': entry['created_at'],
                    'score': entry['sentiment_score']
                })
        
        if len(sentiments) < 2:
            return None
        
        # Calculate trend
        recent_avg = sum(s['score'] for s in sentiments[:5]) / min(5, len(sentiments))
        older_avg = sum(s['score'] for s in sentiments[-5:]) / min(5, len(sentiments))
        
        if recent_avg > older_avg + 10:
            trend = 'improving'
        elif recent_avg < older_avg - 10:
            trend = 'declining'
        else:
            trend = 'stable'
        
        return {
            'trend': trend,
            'recent_average': round(recent_avg, 1),
            'overall_average': round(sum(s['score'] for s in sentiments) / len(sentiments), 1)
        }
