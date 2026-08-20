# LeetCode Java Solutions 🚀


A personal collection of my **LeetCode Java solutions** with an automation workflow that extracts accepted solutions from LeetCode and synchronizes them with GitHub.


This project helps me maintain my DSA practice in a structured GitHub repository while also improving my skills in **Python automation, Playwright, Git, and GitHub**.


---


## 📌 About the Project


I solve Data Structures and Algorithms problems on LeetCode using Java.


After submitting an accepted solution, I run my Python automation script. The script connects to my authenticated Chrome session, finds my latest accepted LeetCode submission, extracts the Java code, saves it as a `.java` file, commits the changes, and pushes them to GitHub.


### Workflow


```text
Solve Problem on LeetCode
          ↓
Submit Java Solution
          ↓
Accepted ✅
          ↓
Run extract_solution.py
          ↓
Find Latest Accepted Submission
          ↓
Extract Java Code
          ↓
Save .java File
          ↓
Git Commit
          ↓
Push to GitHub 🚀
✨ Features
🔍 Detects the latest accepted LeetCode submission
🆕 Detects whether a submission is new
☕ Extracts Java solution code automatically
📁 Creates Java files automatically
♻️ Prevents duplicate synchronization
📝 Automatically creates Git commits
🚀 Automatically pushes solutions to GitHub
🌐 Uses Playwright for browser automation
🔗 Connects to an existing authenticated Chrome session

🛠️ Technologies Used
Java — LeetCode solutions
Python — Automation
Playwright — Browser automation
Git — Version control
GitHub — Repository and solution storage
Chrome DevTools Protocol — Connection to the existing Chrome session

📂 Project Structure
leetcode-github-sync/
│
├── solutions/
│   ├── HeightChecker.java
│   ├── DistributeElementsIntoTwoArraysI.java
│   └── ...
│
├── extract_solution.py
├── last_submission.txt
├── .gitignore
└── README.md
File Description

solutions/

Contains Java solutions extracted from accepted LeetCode submissions.

extract_solution.py

The main automation script responsible for:

Connecting to Chrome
Opening the LeetCode profile
Finding recent accepted submissions
Detecting new submissions
Opening the submission page
Extracting Java code
Creating Java files
Committing changes
Pushing changes to GitHub

last_submission.txt

Stores the latest synchronized LeetCode submission ID to prevent the same submission from being synchronized repeatedly.

⚙️ Setup
Prerequisites
Python 3
Google Chrome
Git
A GitHub account
A LeetCode account
Playwright
Create Virtual Environment
python -m venv venv
Activate Virtual Environment
.\venv\Scripts\Activate.ps1
Install Playwright
pip install playwright
Install Playwright Browser Dependencies
playwright install

🌐 Chrome Setup

The automation connects to an existing Chrome session using the Chrome DevTools Protocol.

Chrome is started with remote debugging enabled:

& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222

The automation connects to:

http://127.0.0.1:9222

The Chrome session must already be logged into LeetCode.

🚀 How to Use
1. Solve a LeetCode Problem

Solve a problem using Java and submit your solution.

2. Make Sure the Submission is Accepted

The automation currently works with accepted submissions shown in the Recent AC section of the LeetCode profile.

3. Run the Extraction Script

Activate the virtual environment:

.\venv\Scripts\Activate.ps1

Run:

python extract_solution.py
4. Automatic GitHub Synchronization

The script automatically:

Opens the LeetCode profile
Finds the latest accepted submission
Checks whether it has already been synchronized
Opens the submission page
Extracts the Java solution
Creates a Java file inside solutions/
Creates a Git commit
Pushes the commit to GitHub

🧪 Example

For example, after submitting:

Distribute Elements Into Two Arrays I

the automation creates:

solutions/
└── DistributeElementsIntoTwoArraysI.java

The solution is then committed and pushed automatically to GitHub.

🔄 Current Workflow

Currently, the automation processes the latest accepted submission.

For example:

Submit Problem
      ↓
Run extract_solution.py
      ↓
Latest AC detected
      ↓
Check Submission ID
      ↓
Extract Java Solution
      ↓
Save Java File
      ↓
Git Commit
      ↓
GitHub Push

If the submission has already been synchronized:

ℹ️ This submission is already synced.
Nothing to do.
📚 LeetCode Practice

This repository is being used to build consistency in Data Structures and Algorithms practice.

Topics covered will include:

Arrays
Strings
Sorting
Searching
Hash Tables
Linked Lists
Stacks
Queues
Trees
Graphs
Recursion
Backtracking
Dynamic Programming
Greedy Algorithms
SQL
🔮 Future Improvements

The automation is being developed gradually.

Planned improvements include:

 Sync multiple unsynchronized submissions
 Maintain complete submission history
 Handle multiple submissions of the same problem
 Add SQL solution extraction
 Support additional programming languages
 Organize solutions by DSA topic
 Add problem difficulty
 Add LeetCode problem links
 Add time and space complexity
 Generate automatic solution statistics
 Automatically update repository README statistics

🎯 Project Goals
Build strong Data Structures and Algorithms skills
Practice Java consistently
Improve Git and GitHub skills
Learn browser automation using Playwright
Automate repetitive development tasks
Maintain a professional DSA portfolio
Track long-term problem-solving progress

👩‍💻 Author

Kanchana D

Computer Science & Engineering Student

GitHub: Kanchana1125

⭐ Acknowledgements
LeetCode — For providing the problem-solving platform
Playwright — For browser automation
GitHub — For repository hosting and version control

📄 License

This project is created for personal learning, practice, and educational purposes.