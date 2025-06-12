# GitLab Duo Demo

## Discussion Summary

# GitLab Duo Demo Runbook: From Planning to Action

This runbook guides you through demonstrating how GitLab Duo accelerates planning by summarizing Epic discussions and generating detailed issues.

---

## 1. Preparation (Do this before the demo)

**Goal:** Set up an Epic with a realistic discussion thread that will be used during the live demo.

**Action:**
1. In your GitLab demo project, navigate to **Plan > Epics** and create a new Epic.
2. Use the copyable blocks below for the title and description.
3. Post the two comments as different users (or the same user, if easier). This creates the discussion thread Duo will summarize.

---

### **Block 1: Epic Title**

Epic: Implement File-Based Batch Transformations

### **Block 2: Epic Description**

> As a user, I want to upload a text file, apply one of the existing transformations to its content, and download the result. This will allow me to process large amounts of text at once instead of copy-pasting short strings, which is inefficient for larger documents.

### **Block 3: First Comment (as Product Manager)**

This is a great V2 feature. For an initial MVP, let's keep the scope tight to deliver value quickly. I propose we limit this to `.txt` files only and set a 5MB file size limit to prevent server overload. We should create a new, dedicated page for this at the route `/batch-transform`. How does that sound from a technical perspective?

### **Block 4: Second Comment (as Lead Developer)**

That sounds feasible. A 5MB limit means we can process the file synchronously without needing a complex background job queue. For the implementation, I'll create a new Flask route that accepts POST requests and a form with `enctype="multipart/form-data"`.

My main concern is security. Learning from the existing `get-file` vulnerability, we must handle the uploaded file securely. This means saving it with a randomized filename to prevent conflicts and, crucially, performing server-side validation to ensure it's actually a text file. We can't trust the browser's content-type header.

### **Block 5: First Comment (as Product Manager)**

Excellent points. Security is non-negotiable. Let's lock in that scope then.

The first issue should be to create the new `/batch-transform` page with a simple upload form and the backend logic to handle a single `.txt` file upload up to 5MB. The core acceptance criteria must include the secure file handling and server-side validation you mentioned.

---

## 2. Live Demo Flow

**Goal:** To showcase how Duo bridges the gap between high-level discussion and actionable development tasks.

### Step A: Demonstrate Epic Discussion Summary

1.  **Navigate:** Start on the Epic page you just prepared.
2.  **Explain:** "Here we have an Epic to add a new feature. As you can see in the comments, the Product Manager and Lead Developer have discussed the scope. They've made several key decisions about file types, size limits, and security requirements."
3.  **Action:** Click the **"Summarize this discussion"** button.
4.  **Highlight:** "Instantly, GitLab Duo reads the entire thread and produces a concise summary of the key decisions. It correctly identified the new `/batch-transform` page, the 5MB limit for `.txt` files, and the critical need for server-side validation. This saves anyone joining the project from having to read the entire history to get up to speed."

### Step B: Demonstrate Issue Description Generation

1.  **Navigate:** From the Epic, click the button to create a new Issue.
2.  **Explain:** "Now that we have alignment, let's turn this plan into an actionable task. I'll create an issue for our developer."
3.  **Action:** For the Issue Title, enter: `Create UI and backend for single file text transformation`.
4.  **Action:** Click into the description box and then click **"Generate issue description"**.
5.  **Highlight:** "Using the context from both the issue title and the Epic discussion we just summarized, Duo generates a complete issue description. Notice it includes a well-written User Story and clear Acceptance Criteria, including the 5MB limit and server validation requirement we saw in the discussion. The task is now perfectly documented and ready for a developer to begin work, all in a matter of seconds."

---

## 3. Key Talking Points & Benefits

* **Reduces Toil:** Eliminates the manual work of summarizing meeting notes or discussion threads.
* **Improves Alignment:** Ensures everyone has a consistent, accurate summary of decisions, reducing misunderstandings.
* **Accelerates Workflow:** Bridges the gap between planning and development seamlessly, turning a conversation into a well-defined task instantly.
* **Captures Nuance:** Duo is smart enough to pull specific details like file size limits and security requirements from the discussion into the generated issue, ensuring critical details aren't lost.

Of course. Here is the next section of the runbook, formatted to be a direct continuation of the previous part. You can copy and paste this entire block directly into the end of your `GitLab-Duo-Demo-runbook.md` file.

***

## Part 2: AI-Powered Development from an Issue

**Goal:** To demonstrate how a developer, starting from a detailed GitLab Issue, uses the full suite of Duo features to implement, test, and deliver a feature securely and efficiently.

### Step C: Code Generation from the Issue

1.  **Navigate:** Start on the page for the **"Implement Batch Transform Feature"** issue that was just created.
2.  **Explain:** "We now have a perfectly documented issue, generated by AI from our planning discussion. As a developer, my next step is to start working on it. I'll create a merge request directly from here, which sets up a new branch for me."
3.  **Action:** Click **"Create merge request"**. On the next screen, ensure "Open in Web IDE" is checked and proceed.
4.  **Explain:** "I'm now in the Web IDE, ready to code. My task is to build a secure file upload feature. Before I write any code myself, I'm going to leverage Duo Chat and the context from our issue."
5.  **Action (Code Suggestions):**
    * Open the `app.py` file.
    * Open the Duo Chat pane.
    * Paste the following detailed prompt into the chat:
        > "Using the information from the current issue, please generate the complete Python code for the new `/batch-transform` route in `app.py`. Make sure to include all the technical and security requirements mentioned, such as handling file uploads, validating for `.txt` files and a 5MB size limit, and using secure filenames."
6.  **Highlight:** "Duo didn't just write a function; it read the issue context and implemented the feature, including the new route, file validation, and security best practices. I'll copy this directly into my `app.py` file."

---

### Step D: Code Explanation & CLI Assistance

1.  **Explain:** "The new code uses a function called `secure_filename`. I want to learn more about it directly from my terminal before moving on."
2.  **Action (GitLab Duo for the CLI):**
    * Switch to your local terminal where `glab` is configured.
    * Run the command:
        > `glab ask "In Flask, what does werkzeug.utils.secure_filename do and why is it important for security?"`
3.  **Highlight:** "Here in my terminal, I get a perfect explanation. This shows how Duo is available everywhere I work, not just in the GitLab UI."

---

### Step E: Test Generation and MR Summary

1.  **Explain:** "Now that the feature is implemented, the most critical step is to ensure it's covered by tests. I'll ask Duo to generate the tests for our new, complex file upload feature."
2.  **Action (Test Generation):**
    * Open (or create) the `tests/test_app.py` file in the Web IDE.
    * In Duo Chat, enter the prompt:
        > "Please generate a comprehensive set of pytest tests for the new `/batch-transform` route. Include tests for a successful `.txt` file upload, a case where the file is too large, and a case where the file has an invalid type (e.g., a `.png`)."
3.  **Highlight:** "This is incredibly powerful. Duo has generated a full test suite covering our main success path and our failure conditions. This ensures our feature is robust and dramatically improves our code quality with minimal effort."
4.  **Action (Commit & MR Summary):**
    * Commit all your changes (the new code in `app.py` and the new tests in `tests/test_app.py`).
    * Navigate to the Merge Request you created. The pipeline will start running.
    * **Explain:** "Now that my code is committed, I need to let my team know what's in this MR."
    * Click the **"Generate summary"** button in the MR description.
5.  **Highlight:** "Duo automatically summarizes my commits, explaining that I've added the new batch transform endpoint and the corresponding unit tests. It's ready for review."

---

### Step F: Root Cause Analysis

1.  **Explain:** "Oh, it looks like my pipeline has failed! This can happen. Let's diagnose the problem."
2.  **Action:**
    * Click into the failed pipeline and the failed `test` job.
    * *(For the demo, you would have already edited a test to fail with `assert 1 == 0`)*.
    * On the failed job log page, click **"View AI summary"**.
3.  **Highlight:** "Instead of digging through logs, Duo pinpoints the exact failure—the test that failed and why. This takes the guesswork out of debugging and lets me fix the issue immediately."