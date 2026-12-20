import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t16-define",
    "foundation": {
        "title": "Foundation: ethics is about right and wrong, and computers add new cases",
        "explanation": "Ethics is the set of principles of right and wrong accepted by an individual or a society. Computer ethics applies standards of conduct to computer users and to the people who build computer systems. The hard cases are often right vs right: each option is defensible, but they conflict.",
        "sections": [
            {
                "kind": "formal",
                "title": "Right vs wrong, right vs right",
                "content": "Stealing or lying is right vs wrong. Choosing between honesty to a client and loyalty to an employer can be right vs right.",
            },
            {
                "kind": "concept",
                "title": "Why study it",
                "content": "To behave responsibly, avoid abuse and catastrophes, address new issues, build law for the internet, and prepare for an online society.",
            },
        ],
        "keywords": ["ethics", "computer ethics", "right vs right", "intellectual property", "privacy", "censorship", "professional code"],
    },
    "nodes": [
        {
            "id": "t16-define",
            "conceptId": "computer-ethics",
            "title": "Computer ethics applies conduct standards to users and builders",
            "explanation": "It is not just etiquette or law: it asks what is right for people who use computers and for people who design, build and ship them.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Definition",
                    "content": "**Ethics**: principles of right and wrong accepted by an individual or society. **Computer ethics**: applying them to computer users and computer professionals.",
                },
                {
                    "kind": "why",
                    "title": "More than legality",
                    "content": "Something can be legal and still unethical; ethics is the reasoning behind the rule, not only the rule itself.",
                },
            ],
            "example": "Reading a colleague's unlogged-in email may break no law you know, but it violates their expectation of privacy.",
            "question": {
                "prompt": "Which best describes computer ethics?",
                "choices": [
                    {"id": "conduct", "text": "Applying standards of right and wrong to computer users and to people who build computer systems"},
                    {"id": "law", "text": "The set of laws that govern the internet"},
                    {"id": "speed", "text": "Principles for making computers faster and cheaper"},
                ],
            },
            "outcomes": {
                "conduct": {
                    "feedback": "Right: conduct standards applied to users and builders.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-dilemma",
                },
                "law": {
                    "feedback": "Not quite: law is one outcome of ethical debate, not the whole definition.",
                    "remediation": "Ethics covers principles beyond written law; computer ethics applies them to users and builders.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ethics-equals-law",
                    "nextNodeId": "t16-define",
                    "reexplainNodeId": "t16-define-reexplain",
                },
                "speed": {
                    "feedback": "Not quite: that is engineering performance, not right and wrong.",
                    "remediation": "Ethics is about conduct and consequences, not speed.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ethics-equals-engineering",
                    "nextNodeId": "t16-define",
                    "reexplainNodeId": "t16-define-reexplain",
                },
            },
            "keywords": ["ethics", "computer ethics", "conduct"],
            "choiceExplanations": {
                "conduct": "Correct: the definition.",
                "law": "Not quite: ethics is broader than law.",
                "speed": "Not quite: that is performance.",
            },
        },
        {
            "id": "t16-define-reexplain",
            "kind": "reexplain",
            "conceptId": "computer-ethics",
            "title": "Breaking it down: ask who is affected",
            "explanation": "Ethical questions concern people: users whose data is read, employers who pay, society that trusts systems. Technical performance is a different question.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "People, not just machines",
                    "content": "Name the affected party, then the harm or benefit.",
                },
            ],
            "example": "Collecting location data affects users' privacy; faster caching affects speed.",
            "question": {
                "prompt": "Which question is an ethical question?",
                "choices": [
                    {"id": "data", "text": "Should the app collect location data it does not need?"},
                    {"id": "perf", "text": "Will caching make the app 30% faster?"},
                ],
            },
            "outcomes": {
                "data": {
                    "feedback": "Right: it asks about a user's rights and data.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-dilemma",
                },
                "perf": {
                    "feedback": "Not quite: that is a performance trade-off.",
                    "remediation": "Ethics asks about rights, harm and fairness, not speed.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ethics-equals-engineering",
                    "nextNodeId": "t16-dilemma",
                },
            },
            "keywords": ["stakeholders"],
            "choiceExplanations": {
                "data": "Correct: it concerns privacy and necessity.",
                "perf": "Not quite: that is engineering.",
            },
        },
        {
            "id": "t16-dilemma",
            "conceptId": "right-vs-right",
            "title": "Hard cases are right vs right, not right vs wrong",
            "explanation": "Stealing and lying are clearly wrong. A dilemma is different: two defensible options conflict, for example honesty to the client versus pressure from the employer. There is no formula; explain why you chose.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The website example",
                    "content": "Boss: \"Send it now, don't test it, or they may cancel.\" Client: wants working software. You: want honesty and a shipped product. The options clash.",
                },
                {
                    "kind": "why",
                    "title": "What to do",
                    "content": "Weigh honesty, the client's interest, employer pressure and professional responsibility, then justify the choice.",
                },
            ],
            "example": "Copying unlicensed software because it \"promotes learning\" is a dilemma: a good goal by a wrong method.",
            "question": {
                "prompt": "Which is a right vs right dilemma?",
                "choices": [
                    {"id": "ship", "text": "Ship the untested website now or delay and tell the client the truth"},
                    {"id": "steal", "text": "Steal the software or pay for it"},
                    {"id": "lie", "text": "Lie on the report or tell the truth"},
                ],
            },
            "outcomes": {
                "ship": {
                    "feedback": "Right: both options have real reasons behind them.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-issues",
                },
                "steal": {
                    "feedback": "Not quite: stealing is the wrong side of a right vs wrong choice.",
                    "remediation": "A dilemma needs two defensible options; theft is not defensible.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dilemma-includes-wrong-option",
                    "nextNodeId": "t16-dilemma",
                    "reexplainNodeId": "t16-dilemma-reexplain",
                },
                "lie": {
                    "feedback": "Not quite: lying is right vs wrong, not right vs right.",
                    "remediation": "Both options in a dilemma can be justified; lying cannot.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dilemma-includes-wrong-option",
                    "nextNodeId": "t16-dilemma",
                    "reexplainNodeId": "t16-dilemma-reexplain",
                },
            },
            "keywords": ["right vs right", "dilemma", "justify"],
            "choiceExplanations": {
                "ship": "Correct: two defensible values conflict.",
                "steal": "Not quite: that has a wrong option.",
                "lie": "Not quite: lying is clearly wrong.",
            },
        },
        {
            "id": "t16-dilemma-reexplain",
            "kind": "reexplain",
            "conceptId": "right-vs-right",
            "title": "Breaking it down: both options need a good reason",
            "explanation": "Test the options: can you defend each one? \"Keep the client informed\" and \"keep the deadline\" can both be defended; \"steal\" cannot.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two good reasons",
                    "content": "A dilemma has a reason on each side, and the reasons pull against each other.",
                },
            ],
            "example": "Privacy versus a promised feature is a dilemma; cheating versus studying is not.",
            "question": {
                "prompt": "Which pair is a real dilemma?",
                "choices": [
                    {"id": "privacy", "text": "Respect a user's privacy or deliver the feature the employer promised"},
                    {"id": "cheat", "text": "Cheat on the exam or study"},
                ],
            },
            "outcomes": {
                "privacy": {
                    "feedback": "Right: both sides have legitimate claims.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-issues",
                },
                "cheat": {
                    "feedback": "Not quite: cheating has no defensible side.",
                    "remediation": "A dilemma needs two defensible options; the privacy case has them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dilemma-includes-wrong-option",
                    "nextNodeId": "t16-issues",
                },
            },
            "keywords": ["dilemma"],
            "choiceExplanations": {
                "privacy": "Correct: privacy vs commitment.",
                "cheat": "Not quite: one option is plainly wrong.",
            },
        },
        {
            "id": "t16-issues",
            "conceptId": "classic-issues",
            "title": "Three classic issues: intellectual property, privacy, censorship",
            "explanation": "IP asks who owns software, text, music and designs. Privacy asks whether secrets stay secret. Censorship asks what content society regulates, guided by its values.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Map an action to an issue",
                    "content": "Reading someone's email -> privacy. Sharing a paid font in your app -> intellectual property. Blocking offensive content on campus -> censorship.",
                },
                {
                    "kind": "why",
                    "title": "They overlap",
                    "content": "Publishing stolen private data can involve privacy and IP at once; the exam usually wants the dominant issue.",
                },
            ],
            "example": "Telling an employer about a candidate's previous dismissal violates the expectation that personal history stays private.",
            "question": {
                "prompt": "A company reads an employee's personal email. Which classic issue does this raise?",
                "choices": [
                    {"id": "privacy", "text": "Privacy"},
                    {"id": "ip", "text": "Intellectual property"},
                    {"id": "censorship", "text": "Censorship"},
                ],
            },
            "outcomes": {
                "privacy": {
                    "feedback": "Right: personal information was exposed.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-ip",
                },
                "ip": {
                    "feedback": "Not quite: no ownership of creative work is at stake.",
                    "remediation": "The harm is exposure of personal information: privacy.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "issues-confused",
                    "nextNodeId": "t16-issues",
                    "reexplainNodeId": "t16-issues-reexplain",
                },
                "censorship": {
                    "feedback": "Not quite: censorship is regulating content, not reading someone's messages.",
                    "remediation": "Reading a private message violates privacy.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "issues-confused",
                    "nextNodeId": "t16-issues",
                    "reexplainNodeId": "t16-issues-reexplain",
                },
            },
            "keywords": ["intellectual property", "privacy", "censorship"],
            "choiceExplanations": {
                "privacy": "Correct: personal data exposed.",
                "ip": "Not quite: no creative work copied.",
                "censorship": "Not quite: no content blocked.",
            },
        },
        {
            "id": "t16-issues-reexplain",
            "kind": "reexplain",
            "conceptId": "classic-issues",
            "title": "Breaking it down: what is harmed?",
            "explanation": "For each case ask: was something personal exposed (privacy)? Was someone's creation copied (IP)? Was content blocked (censorship)?",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One question per issue",
                    "content": "Privacy: who saw it? IP: who owns it? Censorship: what was blocked?",
                },
            ],
            "example": "Copying a paid license key is an IP problem; reading a diary is a privacy problem.",
            "question": {
                "prompt": "Copying a paid software license key and using it raises which issue?",
                "choices": [
                    {"id": "ip", "text": "Intellectual property"},
                    {"id": "privacy", "text": "Privacy"},
                ],
            },
            "outcomes": {
                "ip": {
                    "feedback": "Right: someone's protected product was taken.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-ip",
                },
                "privacy": {
                    "feedback": "Not quite: no personal data was exposed.",
                    "remediation": "You took someone's protected work, not their personal information.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "issues-confused",
                    "nextNodeId": "t16-ip",
                },
            },
            "keywords": ["intellectual property", "privacy"],
            "choiceExplanations": {
                "ip": "Correct: ownership violated.",
                "privacy": "Not quite: that is about personal data.",
            },
        },
        {
            "id": "t16-ip",
            "conceptId": "intellectual-property",
            "title": "IP is protected by copyrights, patents and trademarks",
            "explanation": "Copyright protects an expression (text, music, code as written), a patent protects an invention or process, and a trademark protects a brand name or logo. They are different tools for different things.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Which tool?",
                    "content": "Software source code -> copyright. A novel algorithm's invention -> patent. The product name -> trademark.",
                },
                {
                    "kind": "why",
                    "title": "Why it matters",
                    "content": "Owners can control copying and use; users and developers must know which permission applies.",
                },
            ],
            "example": "The name \"Java\" and its logo are trademarks; much SDK code is copyrighted; some techniques are patented.",
            "question": {
                "prompt": "Which set protects intellectual property?",
                "choices": [
                    {"id": "set", "text": "Copyrights, patents and trademarks"},
                    {"id": "security", "text": "Firewalls, passwords and encryption"},
                    {"id": "people", "text": "Privacy, censorship and anonymity"},
                ],
            },
            "outcomes": {
                "set": {
                    "feedback": "Right: the three IP tools.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-code",
                },
                "security": {
                    "feedback": "Not quite: those protect systems, not ownership of works and ideas.",
                    "remediation": "IP protection is copyright, patent and trademark.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ip-confused-with-security",
                    "nextNodeId": "t16-ip",
                    "reexplainNodeId": "t16-ip-reexplain",
                },
                "people": {
                    "feedback": "Not quite: those are separate ethical issues.",
                    "remediation": "The IP tools are copyrights, patents and trademarks.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ip-confused-with-security",
                    "nextNodeId": "t16-ip",
                    "reexplainNodeId": "t16-ip-reexplain",
                },
            },
            "keywords": ["copyright", "patent", "trademark"],
            "choiceExplanations": {
                "set": "Correct: the three protections.",
                "security": "Not quite: that is security.",
                "people": "Not quite: those are other issues.",
            },
        },
        {
            "id": "t16-ip-reexplain",
            "kind": "reexplain",
            "conceptId": "intellectual-property",
            "title": "Breaking it down: expression, invention, brand",
            "explanation": "Match the thing to the tool: a written work or code -> copyright; a new process -> patent; a name or logo -> trademark.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One example each",
                    "content": "Song lyrics: copyright. A new compression method: patent. The app's name: trademark.",
                },
            ],
            "example": "A logo identifies the source of goods, so it is a trademark.",
            "question": {
                "prompt": "A company wants to protect its product's logo. Which tool fits?",
                "choices": [
                    {"id": "trademark", "text": "Trademark"},
                    {"id": "patent", "text": "Patent"},
                ],
            },
            "outcomes": {
                "trademark": {
                    "feedback": "Right: logos are brand identifiers.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t16-code",
                },
                "patent": {
                    "feedback": "Not quite: patents cover inventions and processes.",
                    "remediation": "A logo is a brand marker, so trademark is the tool.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ip-tools-confused",
                    "nextNodeId": "t16-code",
                },
            },
            "keywords": ["trademark", "patent"],
            "choiceExplanations": {
                "trademark": "Correct: brand identifier.",
                "patent": "Not quite: that is for inventions.",
            },
        },
        {
            "id": "t16-code",
            "conceptId": "professional-code",
            "title": "The professional code starts with the public interest",
            "explanation": "The IEEE-CS/ACM code can be remembered by its order: public interest, then client and employer, then products, judgment, management, profession, colleagues, and self. When duties conflict, the public interest ranks first.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The eight",
                    "content": "1 **public** interest, 2 **client and employer**, 3 **products** meet standards, 4 **judgment** integrity, 5 ethical **management**, 6 **profession** reputation, 7 support **colleagues**, 8 lifelong learning for **self**.",
                },
                {
                    "kind": "why",
                    "title": "Applying it",
                    "content": "Asked to ship insecure software: product standards (#3) and public interest (#1) conflict with client/employer interest (#2).",
                },
            ],
            "example": "A known security hole shipped silently harms users first: public interest outweighs the contract.",
            "question": {
                "prompt": "Which principle comes first in the professional code?",
                "choices": [
                    {"id": "public", "text": "Act in the public interest"},
                    {"id": "employer", "text": "Act in the best interest of client and employer"},
                    {"id": "self", "text": "Participate in lifelong learning"},
                ],
            },
            "outcomes": {
                "public": {
                    "feedback": "Right: the public heads the list.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "employer": {
                    "feedback": "Not quite: client and employer is second, after the public.",
                    "remediation": "The code orders public interest first, then client and employer.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "employer-first",
                    "nextNodeId": "t16-code",
                    "reexplainNodeId": "t16-code-reexplain",
                },
                "self": {
                    "feedback": "Not quite: lifelong learning is last, for self.",
                    "remediation": "Order matters: public interest heads the list.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "employer-first",
                    "nextNodeId": "t16-code",
                    "reexplainNodeId": "t16-code-reexplain",
                },
            },
            "keywords": ["IEEE-CS/ACM", "public interest", "professional code"],
            "choiceExplanations": {
                "public": "Correct: principle 1.",
                "employer": "Not quite: principle 2.",
                "self": "Not quite: principle 8.",
            },
        },
        {
            "id": "t16-code-reexplain",
            "kind": "reexplain",
            "conceptId": "professional-code",
            "title": "Breaking it down: rank the duties",
            "explanation": "When two duties pull apart, the code gives an order. Public safety and honesty outrank a contract, which outranks personal convenience.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Conflict resolution",
                    "content": "Name the principles in tension, then apply the order: public, client/employer, ... , self.",
                },
            ],
            "example": "Shipping a known security flaw serves the contract but endangers users.",
            "question": {
                "prompt": "Shipping insecure software protects the contract but harms users. Which principle should win under the code?",
                "choices": [
                    {"id": "public", "text": "Public interest"},
                    {"id": "employer", "text": "Client and employer interest"},
                ],
            },
            "outcomes": {
                "public": {
                    "feedback": "Right: users are the public and rank first.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "employer": {
                    "feedback": "Not quite: the contract ranks below public safety.",
                    "remediation": "Apply the order: public interest first.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "employer-first",
                    "nextNodeId": None,
                },
            },
            "keywords": ["public interest"],
            "choiceExplanations": {
                "public": "Correct: highest priority.",
                "employer": "Not quite: second priority.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t16.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t16", **enc}, f, ensure_ascii=False)
    print("cos201-java-t16 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
