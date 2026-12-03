CATEGORIES = ["Behavioral", "About you", "Situational", "Ask them"]

QUESTIONS = [
    # Behavioral
    ("Tell me about a time you faced a tough deadline.", "Behavioral",
     "Use STAR: Situation, Task, Action, Result. Spend most of your time on what you did, and end with a measurable result."),
    ("Describe a conflict with a coworker and how you handled it.", "Behavioral",
     "Pick a real disagreement, stay neutral about the other person, and show you listened and found a path forward."),
    ("Tell me about a mistake you made.", "Behavioral",
     "Own it plainly. Spend half your answer on what you changed afterward."),
    ("Give an example of a time you led without formal authority.", "Behavioral",
     "Show influence: how you got buy-in, set direction, and what the team achieved."),
    ("Describe a project you're proud of.", "Behavioral",
     "Choose something relevant to this role. Explain your specific contribution, not just the team's."),
    ("Tell me about a time you received difficult feedback.", "Behavioral",
     "Show you can hear criticism without getting defensive, and name the concrete change you made."),
    ("Describe a time you had to learn something quickly.", "Behavioral",
     "Walk through how you learn: resources, practice, asking for help, and how fast you became useful."),
    # About you
    ("Tell me about yourself.", "About you",
     "Aim for about 90 seconds: present role, a few highlights, and why this job is the logical next step."),
    ("Why do you want this job?", "About you",
     "Connect something specific about the company or role to something you're good at or want to grow into."),
    ("Why are you leaving your current role?", "About you",
     "Stay positive. Focus on what you're moving toward rather than what you're running from."),
    ("What are your greatest strengths?", "About you",
     "Pick two or three that match the job posting and back each with a quick example."),
    ("What is your biggest weakness?", "About you",
     "Choose a real but non-fatal weakness and describe the steps you're taking to improve it."),
    ("Where do you see yourself in five years?", "About you",
     "Show ambition that fits the role. Talk about skills and impact more than titles."),
    ("What salary are you looking for?", "About you",
     "Research the market range first. Give a range anchored to it, and say you're flexible on the total package."),
    # Situational
    ("How would you handle two urgent tasks from different managers?", "Situational",
     "Describe clarifying priorities, communicating tradeoffs openly, and escalating only if they can't agree."),
    ("What would you do in your first 30 days here?", "Situational",
     "Focus on listening, learning the systems and people, and picking one small early win."),
    ("What would you do if you disagreed with your manager's decision?", "Situational",
     "Say you'd raise it privately with data, then commit to the decision once it's made."),
    ("How do you prioritize when everything is important?", "Situational",
     "Name a simple method (impact vs. effort, deadlines, dependencies) and give a quick example."),
    # Ask them
    ("What does success look like in this role after six months?", "Ask them",
     "Shows you care about results and gives you the real expectations."),
    ("How would you describe the team's working style?", "Ask them",
     "Reveals communication habits and whether the culture fits you."),
    ("What are the biggest challenges the team is facing right now?", "Ask them",
     "Lets you tie your experience to their actual problems."),
    ("How does the team handle feedback and growth?", "Ask them",
     "Tells you whether people are developed or just managed."),
    ("What are the next steps in the process?", "Ask them",
     "Always ask this last. It shows interest and tells you when to follow up."),
]

QUESTIONS = [
    {"id": i + 1, "q": q, "cat": c, "tip": t} for i, (q, c, t) in enumerate(QUESTIONS)
]

TIPS = {
    "Before": [
        "Re-read the job posting and match each requirement to an example from your work.",
        "Research the company: product, recent news, competitors.",
        "Prepare 5 stories you can adapt to different behavioral questions.",
        "Test your tech and route ahead of time.",
    ],
    "During": [
        "Pause for a breath before answering. Silence is fine.",
        "Keep answers to about two minutes.",
        "Ask a clarifying question if one is unclear.",
        "Bring two or three questions of your own.",
    ],
    "After": [
        "Send a thank-you email within 24 hours.",
        "Mention one specific thing from the conversation.",
        "Write down what you were asked while it's fresh.",
    ],
}
