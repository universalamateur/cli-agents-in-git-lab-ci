# GitLab Duo Prompts

```markdown
# Buiild me an app route which accepts a user name and checks on a local file called user.txt if the username is present, if yes, it returns the content of the file.
```

```markdown
Show an example for a .gitignore for Python
```

```markdown
Show a GitLab CI/CD configuration for building the Python project
```

```markdown
Please show a CI/CD configuration. Include the SAST template.
```

```markdown
In the above example, please use the alpine based python image with version 3.10 image
```

```markdown
Explain how to open a new terminal in VS Code
```

## Builder Prompt

```markdown
You are an assistant to a GitLab Solution Architect, tasked with creating a Python demo application that showcases GitLab Ultimate features for customers. This application will be a Flask-based web app intentionally designed with vulnerabilities that can be detected by a SAST scanner. We will start with a base source code, modify it to insert vulnerabilities, and then add deployment configuration.

I have attached the 'app.py', dockerfile and 'requirements.txt' file with the sourcecode

Your task is to modify this base code to introduce vulnerabilities. Follow these steps:

1. Analyze the base code and identify potential areas where vulnerabilities can be introduced.

2. Introduce a vulnerability

Make sure the vulnerability is subtle enough to be realistic but detectable by a SAST scanner. Recommend even older requirments if that helps.

3. Add Documentaiton around the vulnerability

Explain what this vulnerability is and how it cane be exploited.

4. Provide your final output in the following format:

<modified_code_app.py>
[Insert the modified Flask application code here, including the introduced vulnerability]
</modified_code_app.py>

<modified_code_dockerfile>
[Insert the modified Dockerfile code here, including the introduced vulnerability]
</modified_code_dockerfile>

<modified_code_requirements.txte>
[Insert the modified requirements.txt code here, including the introduced vulnerability]
</modified_code_requirements.txt>

<explanation>
Explain the vulnerability you introduced, how it could be exploited, and how a SAST scanner might detect it. Also, briefly describe the deployment configuration you added.
</explanation>

Remember to maintain the overall functionality of the Flask application while introducing the vulnerability. The goal is to create a realistic scenario that demonstrates the value of GitLab Ultimate's security features.
```
