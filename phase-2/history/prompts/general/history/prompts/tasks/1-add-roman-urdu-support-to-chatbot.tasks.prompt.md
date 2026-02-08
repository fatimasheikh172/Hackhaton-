---
id: 1
title: Add Roman Urdu Support to Chatbot
stage: tasks
date: 2026-02-05
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 001-todo-chatbot-spec
user: unknown
command: /sp.phr
labels: ["chatbot", "multilingual", "roman-urdu", "tasks", "enhancement"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - F:\todo-app\phase-3\backend\app\api\v1\chat\routes.py
  - F:\todo-app\phase-3\frontend\components\ChatWindow.tsx
  - F:\todo-app\phase-3\test-keyword-mapping.py
tests:
  - F:\todo-app\phase-3\test-keyword-mapping.py
---

# Add Roman Urdu Support to Chatbot

## Summary

Implemented multilingual support in the chatbot to allow users to create, manage, and interact with tasks in both English and Roman Urdu. This enhancement enables users to use familiar language expressions when managing their tasks through the chat interface.

## Description

Modified the backend chat processing logic to recognize and handle Roman Urdu keywords alongside English keywords. Added a comprehensive dictionary mapping Roman Urdu terms to their English equivalents, enabling the chatbot to process commands in both languages seamlessly.

### Technical Details

- Enhanced `process_todo_command()` function with multilingual keyword detection
- Created `ROMAN_URDU_KEYWORDS` dictionary mapping common Roman Urdu terms to English equivalents
- Implemented `detect_language_and_extract_keywords()` function to preprocess messages
- Updated pattern matching to work with both language variants
- Modified help text to indicate multilingual support
- Updated frontend UI to inform users about multilingual capabilities

### Key Roman Urdu Keywords Supported

- **Task Creation**: "bnana", "banaya", "karna", "kar", "kaam", "kaam bnana"
- **Task Completion**: "ho gya", "hogya", "khatam", "mukammal", "complete kar"
- **Task Listing**: "dikhao", "dekho", "dekhna", "sab", "meray kaam"
- **Task Deletion**: "hatana", "hatao", "kardo", "delete kardo"
- **Greetings**: "assalam", "salam", "aoa"

## Outcome and Impact

Successfully added multilingual support to the chatbot allowing users to interact in both English and Roman Urdu. Users can now:
- Create tasks with commands like "Kaam bnana groceries khareedne"
- List tasks with commands like "Meray kaam dikhao"
- Complete tasks with commands like "Grocery shopping complete kar"
- Delete tasks with commands like "Task delete kardo"

The implementation maintains backward compatibility with existing English commands while extending functionality to Roman Urdu speakers.

## Test Results

Created and ran test script (`test-keyword-mapping.py`) to verify keyword mapping functionality. The test confirms that Roman Urdu keywords are correctly transformed to their English equivalents for processing.

## Files Modified

- `backend/app/api/v1/chat/routes.py`: Main implementation with multilingual support
- `frontend/components/ChatWindow.tsx`: UI update to indicate multilingual capability
- `test-keyword-mapping.py`: Test script to verify functionality

## Next Steps

1. Add more comprehensive Roman Urdu vocabulary support
2. Implement cultural context awareness for date/time expressions
3. Expand multilingual support to other languages
4. Add pronunciation guides for Roman Urdu terms in UI
5. Create more sophisticated NLP for better context understanding

## Reflection

The multilingual implementation follows a dictionary-based approach that is simple and maintainable. While this provides immediate value, a more sophisticated NLP approach might be beneficial for complex language constructs in the future. The solution maintains full compatibility with existing functionality while extending reach to Roman Urdu speakers.

## Prompt Text

```
--title "Add-Roman-Urdu-Support-to-Chatbot" --stage "tasks" --json
```

## Response Text

Successfully implemented multilingual support in the chatbot to handle both English and Roman Urdu commands for task management. Updated backend processing logic with comprehensive keyword mapping and frontend UI to inform users about the new capability.