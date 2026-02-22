# Skill: Search and Retrieve

## Description:
Searches across all folders (Inbox, Needs_Action, Done, Logs) for files matching keywords or phrases and returns relevant results.

## Trigger phrases:
- "search for"
- "find file"
- "look for"
- "where is"
- "retrieve"
- "find notes about"

## Steps:
1. Accept search query from user (keywords or phrases).
2. Scan all project folders recursively:
   - `Inbox/`
   - `Needs_Action/`
   - `Done/`
   - `Logs/`
3. For each `.md` file found:
   a. Read the file content.
   b. Search for matching keywords (case-insensitive).
   c. Calculate relevance score based on match frequency.
4. Sort results by relevance score (highest first).
5. For top matches, extract context snippets (surrounding text).
6. Format results showing:
   - File name and location
   - Completion date (if applicable)
   - Matching snippets with highlighted keywords
   - Relevance indicator
7. Display results in a paginated format if many matches.
8. Offer to open or copy any matched file.
