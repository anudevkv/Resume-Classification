# AI Career Assistant Chatbot - User Guide

## 🤖 Overview

The AI Career Assistant is an intelligent chatbot that has replaced the model comparison page. It provides personalized career guidance, resume tips, interview preparation, and skill development advice.

## 🌟 Features

### 1. **Intelligent Context-Aware Responses**
- Provides personalized advice based on your resume analysis history
- Remembers your job category and ATS scores
- Offers tailored recommendations

### 2. **Comprehensive Career Guidance**
- **Resume Tips**: Writing, formatting, and optimization
- **Interview Prep**: Common questions, STAR method, strategies
- **Career Advice**: Path planning, growth opportunities
- **Skill Development**: Learning resources and certifications
- **ATS Optimization**: Improving your resume score
- **Salary Information**: Negotiation tips and research resources

### 3. **Chat History**
- Saves all conversations to database
- Loads previous conversations when you return
- Works for both logged-in users and guests

### 4. **Modern UI**
- Beautiful gradient design
- Smooth animations
- Quick action buttons
- Typing indicators
- Mobile responsive

## 🚀 How to Access

1. Start your Flask application
2. Navigate to the **Comparison** page (now the Chatbot page)
3. Or directly visit: `http://localhost:5000/comparison`

## 💬 Usage Examples

### Quick Start Queries

Try these questions to get started:

#### Resume Help
- "How can I improve my resume?"
- "What's the best resume format?"
- "Give me resume tips"
- "How do I format my resume?"

#### Interview Preparation
- "Help me prepare for an interview"
- "What are common interview questions?"
- "How do I answer behavioral questions?"
- "Tell me about the STAR method"

#### Career Development
- "What career path should I take?"
- "How do I switch careers?"
- "Give me career advice"

#### Skills & Learning
- "What skills should I learn?"
- "Recommend certifications for data science"
- "How can I improve my skills?"

#### ATS Optimization
- "How do I optimize my ATS score?"
- "What is ATS?"
- "Why is my ATS score low?"

#### Salary & Compensation
- "How do I negotiate salary?"
- "Where can I research salaries?"

## 🎯 Personalized Responses

If you're logged in and have analyzed resumes, the chatbot will:

1. **Know Your Category**: "I see you've analyzed resumes in the Data Science category..."
2. **Reference Your ATS Score**: "Your average ATS score is 85/100..."
3. **Provide Targeted Advice**: Category-specific interview questions and skill recommendations
4. **Track Your Progress**: Remembers your previous conversations

## 🔧 Technical Details

### Database Schema

New `chat_messages` table stores:
- User ID (if logged in)
- Session ID (for guest users)
- Message content
- Bot response
- Message type (career_advice, resume_tip, interview, etc.)
- Timestamp

### API Endpoints

- **POST `/chatbot/message`**: Send a message to the chatbot
- **GET `/chatbot/history`**: Retrieve chat history

### Response Categories

The chatbot categorizes responses into:
- `greeting` - Welcome messages
- `resume_tip` - Resume-related advice
- `interview` - Interview preparation
- `career_advice` - Career guidance
- `skill_development` - Learning recommendations
- `ats_optimization` - ATS improvement tips
- `salary_info` - Compensation guidance
- `general` - Default responses

## 📱 Features by Category

### For Software Developers
- Programming best practices
- Technical interview preparation
- Cloud and DevOps skills
- System design guidance
- Relevant certifications (AWS, Azure, etc.)

### For Data Scientists
- Machine learning tips
- Data analysis techniques
- Python/R/SQL recommendations
- Portfolio project ideas
- ML-specific certifications

### For Marketing Professionals
- Digital marketing strategies
- Analytics and SEO tips
- Content creation advice
- Social media best practices
- Marketing tool recommendations

### For All Professionals
- Professional communication
- Project management
- Time management
- Leadership skills
- Soft skills development

## 🎨 UI Features

### Quick Action Buttons
- One-click access to common queries
- Resume Tips, Interview Prep, Skill Development, ATS Optimization

### Visual Elements
- User messages: Blue bubbles (right side)
- Bot messages: Gray bubbles (left side)
- Typing indicator: Animated dots when bot is "thinking"
- Avatars: User icon and robot icon

### Context Banner
Shows relevant information about your resume analysis at the top

## 🔒 Privacy & Data

- Guest users: Conversations stored with session ID
- Logged-in users: Conversations linked to account
- All data stored securely in SQLite database
- Can be cleared by database admin

## 🛠️ Customization

### Adding New Response Patterns

Edit `app.py` in the `generate_chatbot_response()` function:

```python
# Add new keyword patterns
new_keywords = ['keyword1', 'keyword2']

elif any(keyword in user_message for keyword in new_keywords):
    message_type = 'custom_type'
    return "Your custom response", message_type
```

### Modifying UI Colors

Edit `templates/Index/chatbot.html` CSS variables:

```css
:root {
    --primary-color: #4a90e2;
    --user-message-bg: #4a90e2;
    --bot-message-bg: #f1f3f4;
}
```

## 📊 Analytics

The chatbot tracks:
- Total messages sent
- Message types distribution
- User engagement
- Common query patterns

Access via admin dashboard or database queries.

## 🚨 Troubleshooting

### Chat Not Loading
1. Ensure database is migrated: `python update_db.py`
2. Check Flask app is running
3. Clear browser cache

### Messages Not Sending
1. Check browser console for errors
2. Verify `/chatbot/message` endpoint is accessible
3. Check database connection

### Context Not Loading
1. Ensure you're logged in
2. Upload at least one resume
3. Refresh the page

## 🎓 Best Practices

1. **Ask Specific Questions**: "How do I improve my resume?" vs "Resume"
2. **Follow Up**: Ask for clarification or more details
3. **Use Quick Actions**: Fast access to common topics
4. **Review Suggestions**: Save important advice for later
5. **Update Your Resume**: Apply the tips and re-analyze

## 🔮 Future Enhancements

Potential additions:
- Voice input/output
- Multi-language support
- Integration with external APIs (OpenAI GPT)
- Resume file upload directly in chat
- Export conversations as PDF
- Share conversations with mentors
- Integration with job boards

## 📞 Support

For issues or feature requests:
1. Check this guide
2. Review the Flask logs
3. Contact system administrator

---

**Enjoy your AI Career Assistant! 🚀**


