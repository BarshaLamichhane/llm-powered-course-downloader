# LLM-Powered French Course PDF Automation

## Overview

This project is an AI-powered automation tool built to automate repetitive PDF downloads from a French learning platform.

The idea originated while preparing for a FIDE French exam, where downloading lesson PDFs manually became repetitive and time-consuming.

Instead of opening each lesson individually and downloading files one by one, this system allows users to simply type commands such as:

```bash
Download A2 course with 14
```

The system then:

* Uses Google Gemini API to understand the natural language request
* Extracts structured parameters such as:

  * Course level
  * Product ID (PID)
  * Requested action
* Launches a Selenium-based browser automation workflow
* Navigates course pages automatically
* Downloads multiple PDFs per lesson
* Organizes files into structured lesson-wise folders
* Detects invalid or unpaid courses and skips them intelligently

---

# Features

## LLM Integration

* Natural language understanding using Google Gemini API
* Converts user requests into structured commands
* Supports flexible prompts

Example:

```bash
Download A1 course with 11
Get A2 materials with 14
Download pid 14 for A2
```

---

## Selenium Automation

* Opens course pages automatically
* Handles browser navigation
* Downloads multiple PDFs per lesson
* Handles slow-loading downloads
* Detects incomplete downloads (`.crdownload`)
* Skips failed downloads safely

---

## Intelligent File Organization

Creates structured lesson-wise folders:

```bash
Pre-recorded_A2/
│
├── L-1 Le Futur Proche/
├── L-2 Le Passé Composé/
├── Monologues/
```

Folder names are extracted dynamically from the course page.

---

## Error Handling

* Skips invalid or unpaid content
* Handles missing PDFs gracefully
* Prevents crashes from slow-loading pages
* Continues remaining downloads even if one PDF fails

---

# Technologies Used

* Python
* Selenium
* Google Gemini API
* dotenv
* Regex
* Browser Automation
* LLM-based Command Parsing

---

# Project Workflow

```text
User Command
      ↓
Gemini API parses command
      ↓
Extract level + PID + action
      ↓
Selenium launches browser
      ↓
Navigate lessons
      ↓
Download PDFs
      ↓
Organize lesson-wise folders
```

---

# Installation

## 1. Clone the repository

```bash
git clone <your-repository-url>
cd <project-folder>
```

---

## 2. Create virtual environment

```bash
python -m venv env
```

Activate environment:

### macOS/Linux

```bash
source env/bin/activate
```

### Windows

```bash
molenv\Scripts\activate
```

---

## 3. Install dependencies

```bash
pip install selenium google-generativeai python-dotenv pyyaml
```

---

# ChromeDriver Setup

Install ChromeDriver:

### macOS (Homebrew)

```bash
brew install chromedriver
```

Verify installation:

```bash
chromedriver --version
```

Update path in script if necessary:

```python
chrome_driver_path = "/opt/homebrew/bin/chromedriver"
```

---

# Google Gemini API Setup

## 1. Create API key

Get API key:

---

## 2. Create `.env` file

```env
GEMINI_API_KEY=your_api_key_here
```

---

# Running the Project

```bash
python download_french_materialv2.py
```

Example command:

```bash
Download A2 course with 14
```

---

# Example Output

```bash
Detected Level: A2
Detected PID: 14
Action: download
```

```bash
✔ Downloaded Worksheet.pdf → L-2 Le Passé Composé
✔ Downloaded AnswerKey.pdf → L-2 Le Passé Composé
```

---

# Security Note

Login is performed manually by the user.

The automation workflow begins after successful authentication.

This project was developed for educational purposes using authorized course access.

---

# Future Improvements

* Video download support
* Streamlit UI
* Voice command support
* Full AI agent workflow
* Retry mechanism for failed downloads
* Multi-course batch downloads
* LangChain agent integration

---

# Example Use Cases

* Educational material organization
* Repetitive browser automation
* AI-assisted workflow automation
* LLM-powered task execution
* Agentic AI experimentation

---

# Demo

[A short demo video of the project is available on LinkedIn](https://www.linkedin.com/posts/barshalamichhane_ai-llm-automation-ugcPost-7442517229834829824-tzi0?utm_source=share&utm_medium=member_desktop&rcm=ACoAADbiiLgBPd37FFg4HBBq8RfQzKXP8q8f_Z0)


---

# Author

Barsha Lamichhane

AI Engineer | LLM & RAG Systems | Automation | Data Engineering

Open to opportunities in AI, Data, and Automation roles.
