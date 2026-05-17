"""
Seed Data - Populates the database with sample courses, modules, and quizzes.
Run this after initializing the database to have demo content.
"""

import sqlite3
import json

DATABASE = "learning_platform.db"


def seed_database():
    """Populate database with sample courses, modules, quizzes, and an admin user."""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    # Check if data already exists
    count = c.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    if count > 0:
        print("Database already seeded. Skipping.")
        conn.close()
        return

    # ── Courses ──────────────────────────────────────────────
    courses = [
        ("Introduction to Python Programming",
         "Learn Python from scratch. Cover variables, data types, control flow, functions, and data structures with hands-on exercises.",
         "coding", "beginner", "", 4, 6.0),
        ("Cybersecurity Fundamentals",
         "Understand the core principles of cybersecurity including network security, cryptography, and ethical hacking basics.",
         "cybersecurity", "beginner", "", 4, 5.0),
        ("Machine Learning Basics",
         "Explore supervised and unsupervised learning, neural networks, and practical ML applications with Python.",
         "ai", "intermediate", "", 4, 8.0),
        ("Web Development with JavaScript",
         "Build interactive websites using HTML, CSS, and JavaScript. Learn DOM manipulation, APIs, and modern ES6+ features.",
         "coding", "beginner", "", 4, 7.0),
        ("Advanced AI & Deep Learning",
         "Dive deep into CNNs, RNNs, NLP, and reinforcement learning. Build real-world AI models.",
         "ai", "advanced", "", 4, 10.0),
        ("Data Science with Python",
         "Master data analysis using NumPy, Pandas, Matplotlib, and statistical methods for real-world datasets.",
         "data science", "intermediate", "", 4, 8.0),
        ("Public Speaking Mastery",
         "Master the art of public speaking, overcome stage fright, and deliver powerful presentations.",
         "personality", "beginner", "", 3, 4.0),
        ("Emotional Intelligence at Work",
         "Learn to manage your emotions and understand others to build better professional relationships.",
         "soft skills", "intermediate", "", 3, 5.0),
        ("Strategic Leadership",
         "Develop the mindset of a leader. Learn strategic planning, team building, and decision making.",
         "leadership", "advanced", "", 4, 10.0),
        ("Time Management Essentials",
         "Boost your productivity with proven time management techniques and tools.",
         "soft skills", "beginner", "", 2, 3.0),
        ("Body Language Secrets",
         "Understand non-verbal communication to improve your personal and professional presence.",
         "personality", "beginner", "", 4, 4.0),
    ]

    c.executemany(
        "INSERT INTO courses (title, description, category, difficulty, thumbnail_url, total_modules, estimated_hours) VALUES (?,?,?,?,?,?,?)",
        courses,
    )

    # ── Modules ──────────────────────────────────────────────
    modules = [
        # Course 1: Python
        (1, "Variables & Data Types", "text",
         "# Variables & Data Types in Python\n\n"
         "Variables in Python are containers for storing data values. Unlike other languages, Python has no command for declaring a variable.\n\n"
         "## Creating Variables\n```python\nx = 5          # integer\ny = 3.14       # float\nname = 'Alice' # string\nis_active = True  # boolean\n```\n\n"
         "## Data Types\n- **int**: Whole numbers (1, 42, -7)\n- **float**: Decimal numbers (3.14, -0.5)\n- **str**: Text ('hello', \"world\")\n- **bool**: True or False\n- **list**: Ordered collection [1, 2, 3]\n- **dict**: Key-value pairs {'name': 'Alice'}\n\n"
         "## Type Conversion\n```python\nnum_str = '42'\nnum_int = int(num_str)  # Convert string to int\nnum_float = float(num_str)  # Convert to float\n```\n\n"
         "💡 **Tip**: Use `type(variable)` to check a variable's type!",
         "", 1, 15),
        (1, "Control Flow", "text",
         "# Control Flow in Python\n\n"
         "Control flow determines the order in which code statements are executed.\n\n"
         "## If/Elif/Else\n```python\nage = 18\nif age >= 18:\n    print('Adult')\nelif age >= 13:\n    print('Teenager')\nelse:\n    print('Child')\n```\n\n"
         "## For Loops\n```python\nfruits = ['apple', 'banana', 'cherry']\nfor fruit in fruits:\n    print(fruit)\n\n# Range\nfor i in range(5):\n    print(i)  # 0, 1, 2, 3, 4\n```\n\n"
         "## While Loops\n```python\ncount = 0\nwhile count < 5:\n    print(count)\n    count += 1\n```\n\n"
         "## Break and Continue\n- `break`: Exit the loop entirely\n- `continue`: Skip to the next iteration",
         "", 2, 15),
        (1, "Functions", "text",
         "# Functions in Python\n\n"
         "Functions are reusable blocks of code that perform a specific task.\n\n"
         "## Defining Functions\n```python\ndef greet(name):\n    return f'Hello, {name}!'\n\nresult = greet('Alice')  # 'Hello, Alice!'\n```\n\n"
         "## Default Parameters\n```python\ndef power(base, exp=2):\n    return base ** exp\n\npower(3)     # 9\npower(3, 3)  # 27\n```\n\n"
         "## Lambda Functions\n```python\nsquare = lambda x: x ** 2\nprint(square(5))  # 25\n```\n\n"
         "## *args and **kwargs\n```python\ndef flexible(*args, **kwargs):\n    print(args)    # tuple of positional args\n    print(kwargs)  # dict of keyword args\n```",
         "", 3, 20),
        (1, "Lists & Dictionaries", "text",
         "# Lists & Dictionaries\n\n"
         "## Lists\nOrdered, mutable collections.\n```python\nfruits = ['apple', 'banana', 'cherry']\nfruits.append('date')      # Add item\nfruits.remove('banana')    # Remove item\nprint(fruits[0])           # Access by index\nprint(len(fruits))         # Length\n```\n\n"
         "## List Comprehensions\n```python\nsquares = [x**2 for x in range(10)]\nevens = [x for x in range(20) if x % 2 == 0]\n```\n\n"
         "## Dictionaries\nKey-value pairs.\n```python\nstudent = {'name': 'Alice', 'age': 20, 'grade': 'A'}\nprint(student['name'])     # Access value\nstudent['email'] = 'a@b.com'  # Add new key\n```\n\n"
         "## Useful Methods\n```python\nstudent.keys()    # dict_keys(['name', 'age', 'grade'])\nstudent.values()  # dict_values(['Alice', 20, 'A'])\nstudent.items()   # key-value pairs\n```",
         "", 4, 20),

        # Course 2: Cybersecurity
        (2, "Introduction to Cybersecurity", "text",
         "# Introduction to Cybersecurity\n\nCybersecurity is the practice of protecting systems, networks, and programs from digital attacks.\n\n## The CIA Triad\n- **Confidentiality**: Ensuring data is accessible only to authorized users\n- **Integrity**: Maintaining accuracy and trustworthiness of data\n- **Availability**: Ensuring reliable access to information\n\n## Common Threats\n- 🦠 Malware (viruses, worms, ransomware)\n- 🎣 Phishing attacks\n- 🔓 Brute force attacks\n- 💉 SQL injection\n- 🕵️ Man-in-the-middle attacks",
         "", 1, 15),
        (2, "Network Security Basics", "text",
         "# Network Security\n\n## Key Concepts\n- **Firewalls**: Filter incoming/outgoing traffic\n- **IDS/IPS**: Intrusion Detection/Prevention Systems\n- **VPN**: Virtual Private Network for secure connections\n- **DMZ**: Demilitarized Zone for public-facing servers\n\n## Common Protocols\n- HTTPS (port 443) - Secure web traffic\n- SSH (port 22) - Secure remote access\n- SFTP (port 22) - Secure file transfer\n\n## Best Practices\n1. Use strong, unique passwords\n2. Enable multi-factor authentication\n3. Keep software updated\n4. Monitor network traffic regularly",
         "", 2, 15),
        (2, "Cryptography 101", "text",
         "# Cryptography 101\n\n## Types of Encryption\n- **Symmetric**: Same key for encryption/decryption (AES, DES)\n- **Asymmetric**: Public/private key pairs (RSA, ECC)\n\n## Hashing\nOne-way function that produces a fixed-size output:\n- SHA-256, SHA-3\n- MD5 (deprecated, insecure)\n- bcrypt (for passwords)\n\n## Digital Signatures\nVerify authenticity and integrity using asymmetric keys.\n\n## TLS/SSL\nSecures data in transit between client and server.",
         "", 3, 15),
        (2, "Ethical Hacking Overview", "text",
         "# Ethical Hacking\n\n## Phases of Penetration Testing\n1. **Reconnaissance**: Gather information about the target\n2. **Scanning**: Identify vulnerabilities\n3. **Exploitation**: Attempt to exploit vulnerabilities\n4. **Post-Exploitation**: Assess impact\n5. **Reporting**: Document findings\n\n## Tools\n- Nmap - Network scanning\n- Wireshark - Packet analysis\n- Metasploit - Exploitation framework\n- Burp Suite - Web app testing\n\n⚠️ Always get written permission before testing!",
         "", 4, 15),

        # Course 3: ML Basics
        (3, "What is Machine Learning?", "text",
         "# What is Machine Learning?\n\nMachine Learning is a subset of AI that enables systems to learn from data without being explicitly programmed.\n\n## Types of ML\n- **Supervised Learning**: Labeled data (classification, regression)\n- **Unsupervised Learning**: Unlabeled data (clustering, dimensionality reduction)\n- **Reinforcement Learning**: Learning through rewards/penalties\n\n## ML Workflow\n1. Collect Data\n2. Preprocess & Clean\n3. Feature Engineering\n4. Model Selection\n5. Training\n6. Evaluation\n7. Deployment",
         "", 1, 20),
        (3, "Supervised Learning", "text",
         "# Supervised Learning\n\n## Classification\nPredict discrete categories:\n- Spam detection (spam/not spam)\n- Image recognition (cat/dog)\n- Disease diagnosis\n\n## Regression\nPredict continuous values:\n- House price prediction\n- Stock price forecasting\n- Temperature prediction\n\n## Common Algorithms\n- Linear Regression\n- Logistic Regression\n- Decision Trees\n- Random Forests\n- Support Vector Machines (SVM)\n- K-Nearest Neighbors (KNN)",
         "", 2, 20),
        (3, "Unsupervised Learning", "text",
         "# Unsupervised Learning\n\n## Clustering\nGroup similar data points:\n- K-Means Clustering\n- Hierarchical Clustering\n- DBSCAN\n\n## Dimensionality Reduction\nReduce feature space:\n- PCA (Principal Component Analysis)\n- t-SNE\n- UMAP\n\n## Applications\n- Customer segmentation\n- Anomaly detection\n- Recommendation systems\n- Data visualization",
         "", 3, 20),
        (3, "Neural Networks Intro", "text",
         "# Neural Networks\n\n## Architecture\n- **Input Layer**: Receives features\n- **Hidden Layers**: Process information\n- **Output Layer**: Produces predictions\n\n## Key Concepts\n- **Neurons**: Basic computational units\n- **Weights & Biases**: Learnable parameters\n- **Activation Functions**: ReLU, Sigmoid, Softmax\n- **Backpropagation**: Learning algorithm\n\n## Training Process\n1. Forward pass\n2. Calculate loss\n3. Backward pass (gradients)\n4. Update weights\n5. Repeat until convergence",
         "", 4, 25),

        # Course 4: Web Dev
        (4, "HTML & CSS Fundamentals", "text",
         "# HTML & CSS Fundamentals\n\n## HTML Structure\n```html\n<!DOCTYPE html>\n<html>\n<head><title>My Page</title></head>\n<body>\n  <h1>Hello World</h1>\n  <p>This is a paragraph.</p>\n</body>\n</html>\n```\n\n## CSS Basics\n```css\nh1 { color: blue; font-size: 24px; }\n.card { padding: 16px; border-radius: 8px; }\n#main { max-width: 1200px; margin: 0 auto; }\n```\n\n## Flexbox\n```css\n.container {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n}\n```",
         "", 1, 15),
        (4, "JavaScript Basics", "text",
         "# JavaScript Basics\n\n## Variables\n```javascript\nconst name = 'Alice';  // constant\nlet age = 25;          // mutable\n```\n\n## Functions\n```javascript\nfunction greet(name) {\n  return `Hello, ${name}!`;\n}\nconst greet = (name) => `Hello, ${name}!`;\n```\n\n## Arrays\n```javascript\nconst nums = [1, 2, 3, 4, 5];\nnums.map(n => n * 2);     // [2, 4, 6, 8, 10]\nnums.filter(n => n > 3);  // [4, 5]\n```",
         "", 2, 15),
        (4, "DOM Manipulation", "text",
         "# DOM Manipulation\n\n## Selecting Elements\n```javascript\nconst el = document.querySelector('.my-class');\nconst all = document.querySelectorAll('p');\n```\n\n## Modifying Content\n```javascript\nel.textContent = 'New text';\nel.innerHTML = '<strong>Bold</strong>';\nel.style.color = 'red';\nel.classList.add('active');\n```\n\n## Event Listeners\n```javascript\nbutton.addEventListener('click', (e) => {\n  console.log('Clicked!', e.target);\n});\n```",
         "", 3, 20),
        (4, "APIs & Fetch", "text",
         "# APIs & Fetch\n\n## Fetch API\n```javascript\nasync function getData() {\n  const response = await fetch('https://api.example.com/data');\n  const data = await response.json();\n  return data;\n}\n```\n\n## POST Request\n```javascript\nawait fetch('/api/users', {\n  method: 'POST',\n  headers: { 'Content-Type': 'application/json' },\n  body: JSON.stringify({ name: 'Alice' })\n});\n```\n\n## Error Handling\n```javascript\ntry {\n  const res = await fetch(url);\n  if (!res.ok) throw new Error('Network error');\n  const data = await res.json();\n} catch (err) {\n  console.error('Failed:', err);\n}\n```",
         "", 4, 20),

        # Course 5: Advanced AI
        (5, "Deep Neural Networks", "text",
         "# Deep Neural Networks\n\nDeep learning uses multiple hidden layers to learn complex patterns.\n\n## Architectures\n- Feedforward Networks\n- Autoencoders\n- Generative Adversarial Networks (GANs)\n\n## Optimization\n- SGD, Adam, RMSprop\n- Learning rate scheduling\n- Batch normalization\n- Dropout regularization\n\n## Frameworks\n- TensorFlow / Keras\n- PyTorch\n- JAX",
         "", 1, 25),
        (5, "Convolutional Neural Networks", "text",
         "# CNNs\n\n## Architecture\n- Convolutional layers (feature extraction)\n- Pooling layers (downsampling)\n- Fully connected layers (classification)\n\n## Applications\n- Image classification\n- Object detection (YOLO, SSD)\n- Image segmentation\n- Style transfer\n\n## Famous Models\n- LeNet, AlexNet, VGG\n- ResNet, Inception\n- EfficientNet",
         "", 2, 25),
        (5, "Natural Language Processing", "text",
         "# NLP\n\n## Key Tasks\n- Text classification\n- Named Entity Recognition (NER)\n- Machine translation\n- Sentiment analysis\n- Question answering\n\n## Techniques\n- Tokenization\n- Word embeddings (Word2Vec, GloVe)\n- Attention mechanism\n- Transformers (BERT, GPT)\n\n## Modern NLP\nLarge Language Models (LLMs) have revolutionized NLP with pre-trained transformers.",
         "", 3, 30),
        (5, "Reinforcement Learning", "text",
         "# Reinforcement Learning\n\n## Core Concepts\n- **Agent**: The learner/decision maker\n- **Environment**: What the agent interacts with\n- **State**: Current situation\n- **Action**: What the agent can do\n- **Reward**: Feedback signal\n\n## Algorithms\n- Q-Learning\n- Deep Q-Network (DQN)\n- Policy Gradient\n- Actor-Critic (A2C, PPO)\n\n## Applications\n- Game playing (AlphaGo, Atari)\n- Robotics\n- Self-driving cars\n- Resource optimization",
         "", 4, 30),

        # Course 6: Data Science
        (6, "NumPy & Pandas", "text",
         "# NumPy & Pandas\n\n## NumPy\n```python\nimport numpy as np\narr = np.array([1, 2, 3, 4, 5])\nprint(arr.mean())   # 3.0\nprint(arr.shape)    # (5,)\n```\n\n## Pandas\n```python\nimport pandas as pd\ndf = pd.read_csv('data.csv')\ndf.head()           # First 5 rows\ndf.describe()       # Statistics\ndf['column'].value_counts()\n```\n\n## Data Selection\n```python\ndf.loc[0:5, 'name']           # By label\ndf.iloc[0:5, 0]               # By position\ndf[df['age'] > 25]            # Filtering\n```",
         "", 1, 20),
        (6, "Data Visualization", "text",
         "# Data Visualization\n\n## Matplotlib\n```python\nimport matplotlib.pyplot as plt\nplt.plot(x, y)\nplt.xlabel('X Axis')\nplt.ylabel('Y Axis')\nplt.title('My Plot')\nplt.show()\n```\n\n## Seaborn\n```python\nimport seaborn as sns\nsns.heatmap(corr_matrix, annot=True)\nsns.boxplot(x='category', y='value', data=df)\n```\n\n## Best Practices\n- Choose the right chart type\n- Label axes clearly\n- Use color meaningfully\n- Don't distort data",
         "", 2, 20),
        (6, "Statistical Analysis", "text",
         "# Statistical Analysis\n\n## Descriptive Statistics\n- Mean, Median, Mode\n- Standard Deviation, Variance\n- Percentiles, Quartiles\n\n## Inferential Statistics\n- Hypothesis Testing (t-test, chi-square)\n- Confidence Intervals\n- p-values and significance\n- Correlation vs Causation\n\n## Probability\n- Bayes' Theorem\n- Normal Distribution\n- Central Limit Theorem",
         "", 3, 25),
        (6, "Data Cleaning", "text",
         "# Data Cleaning\n\n## Common Issues\n- Missing values\n- Duplicate records\n- Inconsistent formatting\n- Outliers\n\n## Techniques\n```python\n# Handle missing values\ndf.dropna()                    # Remove rows\ndf.fillna(df.mean())          # Fill with mean\n\n# Remove duplicates\ndf.drop_duplicates()\n\n# Fix data types\ndf['date'] = pd.to_datetime(df['date'])\ndf['price'] = df['price'].astype(float)\n\n# Handle outliers\nQ1 = df['col'].quantile(0.25)\nQ3 = df['col'].quantile(0.75)\nIQR = Q3 - Q1\n```",
         "", 4, 20),
         
        # Course 7: Public Speaking
        (7, "Overcoming Stage Fright", "text", "# Overcoming Stage Fright\n\nStage fright is natural. Here is how to manage it:\n\n1. **Preparation**: Know your material inside out.\n2. **Visualization**: Imagine a successful presentation.\n3. **Breathing**: Use deep breathing techniques.", "", 1, 10),
        (7, "Crafting Your Message", "text", "# Crafting Your Message\n\nYour message should be clear and concise.\n\n- Start with a hook\n- Use storytelling\n- End with a call to action", "", 2, 10),
        
        # Course 8: Emotional Intelligence
        (8, "Self-Awareness", "text", "# Self-Awareness\n\nThe foundation of EQ. Understanding your own emotions as they happen.", "", 1, 15),
        
        # Course 9: Leadership
        (9, "Visionary Thinking", "text", "# Visionary Thinking\n\nLeaders must look ahead. How to build a long-term strategy.", "", 1, 20),
        
        # Course 11: Body Language Secrets
        (11, "The Fundamentals of Body Language", "text", "# The Fundamentals of Body Language\n\nBody language accounts for a significant portion of our communication. Understanding the '7-38-55' rule is crucial:\n\n- **7%**: Words\n- **38%**: Tone of voice\n- **55%**: Body language\n\n## Key Principles\n1. **Clusters**: Look for multiple signals that agree.\n2. **Context**: Consider the situation.\n3. **Congruence**: Do the words match the body language?", "", 1, 15),
        (11, "Mastering Facial Expressions", "text", "# Mastering Facial Expressions\n\nThe face is the most expressive part of the body. There are seven universal emotions recognized worldwide:\n\n1. Happiness\n2. Sadness\n3. Fear\n4. Disgust\n5. Anger\n6. Surprise\n7. Contempt\n\n## Micro-expressions\nMicro-expressions are fleeting facial expressions that last only a fraction of a second. They often reveal a person's true emotions before they can mask them.", "", 2, 20),
        (11, "Posture and Gestures", "text", "# Posture and Gestures\n\nHow you stand and move your hands sends powerful signals to those around you.\n\n## Power Posing\nStanding in an 'open' posture (shoulders back, feet apart) can actually increase testosterone and decrease cortisol, making you feel more confident.\n\n## Hand Gestures\n- **Steepling**: Shows confidence and authority.\n- **Palm positions**: Upward palms suggest openness; downward palms suggest dominance.", "", 3, 20),
        (11, "Proxemics and Haptics", "text", "# Proxemics and Haptics\n\n## Proxemics (Personal Space)\n- **Intimate Zone**: 0-18 inches\n- **Personal Zone**: 1.5-4 feet\n- **Social Zone**: 4-12 feet\n- **Public Zone**: 12+ feet\n\n## Haptics (Touch)\nTouch can build rapport but must be used carefully depending on cultural and professional contexts.", "", 4, 15),
    ]

    c.executemany(
        "INSERT INTO modules (course_id, title, content_type, content, video_url, order_index, xp_reward) VALUES (?,?,?,?,?,?,?)",
        modules,
    )

    # ── Quizzes ──────────────────────────────────────────────
    quizzes = [
        # Module 1 (Python - Variables)
        # Module 1 (Python - Variables)
        (1, "What is the correct way to create a variable in Python?", '["var x = 5", "x = 5", "int x = 5", "let x = 5"]', 1, 1, "In Python, you simply assign a value with = without declaring a type."),
        (1, "Which of these is NOT a Python data type?", '["int", "float", "char", "bool"]', 2, 1, "Python uses 'str' for strings, not 'char'."),
        (1, "What does type(42.0) return?", '["<class \'int\'>", "<class \'float\'>", "<class \'str\'>", "<class \'list\'>"]', 1, 1, "42.0 has a decimal point, so it is a float."),
        
        # Module 2 (Python - Control Flow)
        (2, "What keyword starts a conditional statement?", '["when", "if", "switch", "case"]', 1, 1, "Python uses 'if' for conditionals."),
        (2, "What does range(3) produce?", '["[1, 2, 3]", "[0, 1, 2]", "[0, 1, 2, 3]", "[3]"]', 1, 1, "range(3) generates numbers starting from 0 up to 3 (exclusive)."),

        # Module 3 (Python - Functions)
        (3, "Which keyword defines a function in Python?", '["function", "func", "def", "fn"]', 2, 1, "Python uses 'def' for function definitions."),
        
        # Module 5 (Cybersecurity - Intro)
        (5, "What does CIA stand for in security?", '["Central Agency", "Confidentiality, Integrity, Availability", "Cyber Integrity", "Critical Access"]', 1, 1, "The CIA triad is the foundation of security."),
        
        # Course 7: Public Speaking
        # Course 7: Public Speaking
        (7, "What is the 'Rule of Three' in speaking?", '["Repeat 3 times", "Three main points", "Three minute intro", "Three slides"]', 1, 2, "People remember things best in groups of three."),

        # Module 5 (Cybersecurity - Intro)
        (5, "What does CIA stand for in cybersecurity?", '["Central Intelligence Agency", "Confidentiality, Integrity, Availability", "Cyber Intelligence Analysis", "Critical Infrastructure Assessment"]', 1, 2, "The CIA Triad is the foundation of cybersecurity."),
        (5, "Which is a type of malware?", '["Firewall", "Ransomware", "VPN", "API"]', 1, 1, "Ransomware encrypts files and demands payment, making it a type of malware."),

        # Module 6 (Network Security)
        (6, "What does a firewall do?", '["Encrypts data", "Filters network traffic", "Stores passwords", "Creates backups"]', 1, 1, "Firewalls monitor and filter incoming/outgoing network traffic."),

        # Module 7 (Crypto)
        (7, "What is symmetric encryption?", '["Uses two different keys", "Uses the same key for encryption and decryption", "Uses no keys", "Uses only public keys"]', 1, 2, "Symmetric encryption uses a single shared key for both operations."),

        # Module 8 (Ethical Hacking)
        (8, "What is the first phase of penetration testing?", '["Exploitation", "Reconnaissance", "Reporting", "Scanning"]', 1, 2, "Reconnaissance (information gathering) is always the first step."),

        # Module 9 (ML - What is ML)
        (9, "Which type of ML uses labeled data?", '["Unsupervised", "Reinforcement", "Supervised", "Semi-supervised"]', 2, 2, "Supervised learning uses labeled training data to learn input-output mappings."),

        # Module 10 (Supervised)
        (10, "Which is a classification task?", '["Predicting house prices", "Spam detection", "Weather forecasting", "Stock prediction"]', 1, 2, "Spam detection classifies emails into discrete categories (spam/not spam)."),

        # Module 11 (Unsupervised)
        (11, "K-Means is used for:", '["Classification", "Regression", "Clustering", "Encryption"]', 2, 2, "K-Means groups similar data points into clusters."),

        # Module 12 (Neural Networks)
        (12, "What is backpropagation?", '["A data cleaning method", "An algorithm for updating neural network weights", "A type of neural network", "A database operation"]', 1, 3, "Backpropagation calculates gradients to update weights during training."),

        # Module 13 (HTML/CSS)
        (13, "What does HTML stand for?", '["Hyper Text Markup Language", "High Tech Modern Language", "Hyper Transfer Markup Language", "Home Tool Markup Language"]', 0, 1, "HTML stands for Hyper Text Markup Language."),

        # Module 14 (JS Basics)
        (14, "Which keyword declares a constant in JavaScript?", '["var", "let", "const", "static"]', 2, 1, "The 'const' keyword declares a variable that cannot be reassigned."),

        # Module 15 (DOM)
        (15, "Which method selects an element by CSS selector?", '["getElementById", "querySelector", "getElement", "findElement"]', 1, 1,
         "querySelector uses CSS selectors to find elements in the DOM."),

        # Module 16 (APIs)
        (16, "What does the Fetch API return?", '["A string", "A Promise", "An array", "A number"]', 1, 2,
         "Fetch returns a Promise that resolves to the Response object."),

        # Modules 17-24 (Advanced AI & Data Science)
        (17, "What is dropout in deep learning?", '["Removing training data", "A regularization technique", "A type of network", "A loss function"]', 1, 3,
         "Dropout randomly deactivates neurons during training to prevent overfitting."),
        (18, "What layer extracts features in a CNN?", '["Pooling layer", "Dense layer", "Convolutional layer", "Input layer"]', 2, 3,
         "Convolutional layers apply filters to extract spatial features."),
        (19, "What architecture powers GPT models?", '["CNN", "RNN", "Transformer", "GAN"]', 2, 3,
         "GPT models are based on the Transformer architecture."),
        (20, "In RL, what provides feedback to the agent?", '["The dataset", "The reward signal", "The loss function", "The optimizer"]', 1, 3,
         "The reward signal tells the agent how well it performed."),
        (21, "What library is Pandas built on?", '["TensorFlow", "NumPy", "SciPy", "Matplotlib"]', 1, 2,
         "Pandas is built on top of NumPy for numerical operations."),
        (22, "Which chart is best for showing distribution?", '["Pie chart", "Bar chart", "Histogram", "Line chart"]', 2, 2,
         "Histograms show the distribution of a continuous variable."),
        (23, "What is a p-value?", '["A correlation coefficient", "Probability of observing results given null hypothesis", "A data type", "A visualization"]', 1, 3,
         "The p-value measures evidence against the null hypothesis."),
        (24, "How do you handle missing values in Pandas?", '["df.remove()", "df.dropna() or df.fillna()", "df.clean()", "df.fix()"]', 1, 2,
         "Pandas provides dropna() and fillna() for handling missing data."),
    ]

    c.executemany(
        "INSERT INTO quizzes (module_id, question, options, correct_answer, difficulty, explanation) VALUES (?,?,?,?,?,?)",
        quizzes,
    )

    # ── Flashcards ───────────────────────────────────────────
    flashcards = [
        (1, "What is a variable in Python?", "A container for storing data values."),
        (1, "How do you check the data type of a variable?", "Use the type() function."),
        (1, "Is Python statically typed or dynamically typed?", "Dynamically typed."),
        (5, "What is the primary goal of Confidentiality?", "Ensuring data is accessible only to authorized users."),
        (5, "What does 'Integrity' mean in the CIA Triad?", "Maintaining the accuracy and trustworthiness of data."),
    ]
    c.executemany("INSERT INTO flashcards (module_id, question, answer) VALUES (?,?,?)", flashcards)

    # ── Discussions ──────────────────────────────────────────
    discussions = [
        (1, 1, "This is so much easier than Java!"),
        (1, 1, "Does Python 3.12 have any major changes for variables?"),
        (5, 1, "The CIA triad is really the core of everything."),
    ]
    c.executemany("INSERT INTO discussions (module_id, user_id, message) VALUES (?,?,?)", discussions)

    # ── Ratings ──────────────────────────────────────────────
    ratings = [
        (1, 1, 5, "Excellent introduction to Python!"),
        (2, 1, 4, "Very clear explanation of security basics."),
        (3, 1, 5, "Love the ML workflow section."),
    ]
    c.executemany("INSERT INTO course_ratings (course_id, user_id, rating, comment) VALUES (?,?,?,?)", ratings)

    # ── YouTube Videos ──────────────────────────────────────
    # (module_id, title, youtube_url, channel_name, duration)
    youtube_videos = [
        # Course 1: Python — Module 1: Variables & Data Types
        (1, "Python Variables & Data Types Explained", "https://www.youtube.com/watch?v=cQT33yu9pY8", "Programming with Mosh", "11:49"),
        (1, "Python Tutorial for Beginners - Variables", "https://www.youtube.com/watch?v=kqtD5dpn9C8", "Programming with Mosh", "6:01"),
        (1, "Python Data Types — Full Course", "https://www.youtube.com/watch?v=gCCVsvgR2KU", "Bro Code", "12:17"),

        # Course 1: Python — Module 2: Control Flow
        (2, "Python If Else & Loops — Beginner Tutorial", "https://www.youtube.com/watch?v=Zp5MuPOtsSY", "Programming with Mosh", "10:18"),
        (2, "Python for Beginners – Control Flow", "https://www.youtube.com/watch?v=rAvD-6MpTw4", "Corey Schafer", "17:39"),
        (2, "Loops in Python — Full Tutorial", "https://www.youtube.com/watch?v=94UHCEmprCY", "Corey Schafer", "10:14"),

        # Course 1: Python — Module 3: Functions
        (3, "Python Functions — Programming with Mosh", "https://www.youtube.com/watch?v=u-OmVr_fT4s", "Programming with Mosh", "13:43"),
        (3, "Python Functions Tutorial", "https://www.youtube.com/watch?v=9Os0o3wzS_I", "Corey Schafer", "21:48"),

        # Course 1: Python — Module 4: Lists & Dictionaries
        (4, "Python Lists, Tuples, and Sets", "https://www.youtube.com/watch?v=W8KRzm-HUcc", "Corey Schafer", "29:05"),
        (4, "Python Dictionaries — Complete Tutorial", "https://www.youtube.com/watch?v=daefaLgNkw0", "Corey Schafer", "17:07"),

        # Course 2: Cybersecurity — Module 5: Intro to Cybersecurity
        (5, "Cybersecurity Full Course for Beginners", "https://www.youtube.com/watch?v=U_P23SqJaDc", "freeCodeCamp", "15:31:10"),
        (5, "What is Cybersecurity?", "https://www.youtube.com/watch?v=inWWhr5tnEA", "NetworkChuck", "13:45"),
        (5, "The CIA Triad — Cybersecurity Basics", "https://www.youtube.com/watch?v=6vri_YDJGa4", "Professor Messer", "4:52"),

        # Course 2: Cybersecurity — Module 6: Network Security
        (6, "Network Security Tutorial for Beginners", "https://www.youtube.com/watch?v=qiQR5rTSshw", "edureka!", "40:47"),
        (6, "Firewalls Explained — How They Work", "https://www.youtube.com/watch?v=kDEX1HXybrU", "PowerCert Animated Videos", "5:24"),

        # Course 2: Cybersecurity — Module 7: Cryptography 101
        (7, "Cryptography Explained — Simply", "https://www.youtube.com/watch?v=jhXCTbFnK8o", "Fireship", "8:32"),
        (7, "Encryption & Cryptography Tutorial", "https://www.youtube.com/watch?v=6_Cxj5WKpIw", "The Cyber Mentor", "18:35"),

        # Course 2: Cybersecurity — Module 8: Ethical Hacking
        (8, "Ethical Hacking in 15 Hours — Full Course", "https://www.youtube.com/watch?v=3Kq1MIfTWCE", "freeCodeCamp", "15:22:32"),
        (8, "What is Ethical Hacking? — Penetration Testing", "https://www.youtube.com/watch?v=C6IVuagjssg", "NetworkChuck", "11:15"),

        # Course 3: ML Basics — Module 9: What is ML?
        (9, "Machine Learning Explained in 10 Minutes", "https://www.youtube.com/watch?v=ukzFI9rgwfU", "Simplilearn", "10:13"),
        (9, "Machine Learning for Everybody — Full Course", "https://www.youtube.com/watch?v=i_LwzRVP7bg", "freeCodeCamp", "3:54:06"),
        (9, "But what is Machine Learning?", "https://www.youtube.com/watch?v=IHZwWFHWa-w", "3Blue1Brown", "15:11"),

        # Course 3: ML Basics — Module 10: Supervised Learning
        (10, "Supervised Learning Explained", "https://www.youtube.com/watch?v=4qVRBYAdLAo", "StatQuest", "10:52"),
        (10, "Supervised vs Unsupervised Learning", "https://www.youtube.com/watch?v=rHeaoaiBM6Y", "IBM Technology", "6:35"),

        # Course 3: ML Basics — Module 11: Unsupervised Learning
        (11, "Unsupervised Learning — Clustering and Association", "https://www.youtube.com/watch?v=IUn8k5zSI6g", "StatQuest", "8:13"),
        (11, "K-Means Clustering — The Math Behind It", "https://www.youtube.com/watch?v=4b5d3muPQmA", "StatQuest", "8:31"),

        # Course 3: ML Basics — Module 12: Neural Networks
        (12, "But what is a Neural Network?", "https://www.youtube.com/watch?v=aircAruvnKk", "3Blue1Brown", "19:13"),
        (12, "Neural Networks Explained — Machine Learning", "https://www.youtube.com/watch?v=0QczhVg5HaI", "Simplilearn", "13:05"),
        (12, "Build a Neural Network in Python", "https://www.youtube.com/watch?v=w8yWXqWQYmU", "Sentdex", "7:43"),

        # Course 4: Web Dev — Module 13: HTML & CSS
        (13, "HTML & CSS Full Course for Beginners", "https://www.youtube.com/watch?v=mU6anWqZJcc", "freeCodeCamp", "6:31:35"),
        (13, "HTML Crash Course For Absolute Beginners", "https://www.youtube.com/watch?v=UB1O30fR-EE", "Traversy Media", "1:00:42"),
        (13, "CSS Tutorial — Zero to Hero", "https://www.youtube.com/watch?v=1Rs2ND1ryYc", "freeCodeCamp", "6:18:37"),

        # Course 4: Web Dev — Module 14: JavaScript Basics
        (14, "JavaScript Tutorial for Beginners", "https://www.youtube.com/watch?v=W6NZfCO5SIk", "Programming with Mosh", "48:17"),
        (14, "Learn JavaScript — Full Course", "https://www.youtube.com/watch?v=PkZNo7MFNFg", "freeCodeCamp", "3:26:43"),

        # Course 4: Web Dev — Module 15: DOM Manipulation
        (15, "JavaScript DOM Manipulation — Full Course", "https://www.youtube.com/watch?v=5fb2aPlgoys", "freeCodeCamp", "2:11:27"),
        (15, "JavaScript DOM Tutorial", "https://www.youtube.com/watch?v=0ik6X4DJKCc", "The Net Ninja", "2:16"),

        # Course 4: Web Dev — Module 16: APIs & Fetch
        (16, "JavaScript Fetch API — Beginners Guide", "https://www.youtube.com/watch?v=cuEtnrL9-H0", "Traversy Media", "29:02"),
        (16, "Async JavaScript & Fetch API", "https://www.youtube.com/watch?v=PoRJizFvM7s", "Traversy Media", "46:20"),

        # Course 5: Advanced AI — Module 17: Deep Neural Networks
        (17, "Deep Learning Full Course — Neural Networks", "https://www.youtube.com/watch?v=VyWAvY2CF9c", "freeCodeCamp", "6:14:07"),
        (17, "Deep Learning Crash Course for Beginners", "https://www.youtube.com/watch?v=VyWAvY2CF9c", "freeCodeCamp", "1:25:35"),

        # Course 5: Advanced AI — Module 18: CNNs
        (18, "Convolutional Neural Networks Explained", "https://www.youtube.com/watch?v=YRhxdVk_sIs", "Deeplizard", "8:57"),
        (18, "CNNs Explained — How Image Recognition Works", "https://www.youtube.com/watch?v=JB8T_zN7ZC0", "3Blue1Brown", "26:17"),

        # Course 5: Advanced AI — Module 19: NLP
        (19, "Natural Language Processing (NLP) Tutorial", "https://www.youtube.com/watch?v=fOvTtapxa9c", "freeCodeCamp", "1:41:59"),
        (19, "Transformers Explained — GPT & BERT", "https://www.youtube.com/watch?v=SZorAJ4I-sA", "StatQuest", "14:45"),

        # Course 5: Advanced AI — Module 20: Reinforcement Learning
        (20, "Reinforcement Learning in 3 Hours — Full Course", "https://www.youtube.com/watch?v=Mut_u40Sqz4", "Nicholas Renotte", "3:03:22"),
        (20, "Reinforcement Learning Explained Simply", "https://www.youtube.com/watch?v=JgvyzIkgxF0", "Edureka", "10:42"),

        # Course 6: Data Science — Module 21: NumPy & Pandas
        (21, "NumPy Tutorial for Beginners", "https://www.youtube.com/watch?v=QUT1VHiLmmI", "freeCodeCamp", "58:41"),
        (21, "Pandas Tutorial — Data Analysis with Python", "https://www.youtube.com/watch?v=vmEHCJofslg", "Programming with Mosh", "1:00:27"),
        (21, "Complete Pandas Tutorial", "https://www.youtube.com/watch?v=2uvysYbKdjM", "Corey Schafer", "36:23"),

        # Course 6: Data Science — Module 22: Data Visualization
        (22, "Matplotlib Tutorial — Full Course", "https://www.youtube.com/watch?v=UO98lJQ3QGI", "freeCodeCamp", "3:42:28"),
        (22, "Python Data Visualization with Seaborn", "https://www.youtube.com/watch?v=6GUZXDef2U0", "Kimberly Fessel", "32:17"),

        # Course 6: Data Science — Module 23: Statistical Analysis
        (23, "Statistics Full Course for Data Science", "https://www.youtube.com/watch?v=xxpc-HPKN28", "freeCodeCamp", "8:15:12"),
        (23, "Hypothesis Testing Explained Simply", "https://www.youtube.com/watch?v=0oc49DyA3hU", "StatQuest", "11:44"),

        # Course 6: Data Science — Module 24: Data Cleaning
        (24, "Data Cleaning with Pandas — Tutorial", "https://www.youtube.com/watch?v=ZOX18HfLHGQ", "Alex The Analyst", "21:59"),
        (24, "Data Cleaning in Python — Full Guide", "https://www.youtube.com/watch?v=bDhvCp3_lYw", "Rob Mulla", "38:14"),

        # Course 7: Public Speaking — Module 25: Overcoming Stage Fright
        (25, "How to Overcome Stage Fright", "https://www.youtube.com/watch?v=MEDgtjpycYg", "TEDx Talks", "13:18"),
        (25, "Public Speaking Tips — Conquer Your Fear", "https://www.youtube.com/watch?v=tShavGuo0_E", "Improvement Pill", "6:02"),

        # Course 7: Public Speaking — Module 26: Crafting Your Message
        (26, "How to Structure a Powerful Speech", "https://www.youtube.com/watch?v=Unzc731iCUY", "TEDx Talks", "12:26"),
        (26, "The Secret Structure of Great Talks", "https://www.youtube.com/watch?v=1nYFpuc2Umk", "TED", "18:00"),

        # Course 8: Emotional Intelligence — Module 27: Self-Awareness
        (27, "Emotional Intelligence — Daniel Goleman", "https://www.youtube.com/watch?v=Y7m9eNoB3NU", "BigThink", "5:16"),
        (27, "How to Improve Emotional Intelligence", "https://www.youtube.com/watch?v=n9h8fG1DKhA", "The School of Life", "6:52"),

        # Course 9: Strategic Leadership — Module 28: Visionary Thinking
        (28, "Strategic Thinking Skills for Leaders", "https://www.youtube.com/watch?v=pIFBUVraxMQ", "Harvard Business Review", "4:33"),
        (28, "How Great Leaders Think — Simon Sinek", "https://www.youtube.com/watch?v=qp0HIF3SfI4", "TED", "17:57"),

        # Course 11: Body Language — Module 29: Fundamentals
        (29, "How to Read Body Language", "https://www.youtube.com/watch?v=4jwUXV4QaTw", "Vanessa Van Edwards", "14:12"),
        (29, "Body Language — The Key to Your Subconscious", "https://www.youtube.com/watch?v=rk_SMBIW1mg", "TEDx Talks", "16:29"),

        # Course 11: Body Language — Module 30: Facial Expressions
        (30, "Reading Micro Expressions — Lie Detection", "https://www.youtube.com/watch?v=hByLBV_8r4k", "Vanessa Van Edwards", "11:07"),
        (30, "The 7 Universal Facial Expressions", "https://www.youtube.com/watch?v=DuX3-yc7S3E", "Science of People", "8:24"),

        # Course 11: Body Language — Module 31: Posture and Gestures
        (31, "Power Posing — Amy Cuddy TED Talk", "https://www.youtube.com/watch?v=Ks-_Mh1QhMc", "TED", "21:02"),
        (31, "Hand Gestures that Make People Listen", "https://www.youtube.com/watch?v=ZZZ7k8cMA-4", "Vanessa Van Edwards", "10:17"),

        # Course 11: Body Language — Module 32: Proxemics and Haptics
        (32, "Understanding Personal Space — Proxemics", "https://www.youtube.com/watch?v=KLj7fGfXbQI", "Communication Coach", "6:45"),
        (32, "Non-verbal Communication Skills", "https://www.youtube.com/watch?v=SKhBchVqrxQ", "TED-Ed", "4:47"),
    ]
    c.executemany("INSERT INTO youtube_videos (module_id, title, youtube_url, channel_name, duration) VALUES (?,?,?,?,?)", youtube_videos)

    # ── Default Admin User ──────────────────────────────────
    from werkzeug.security import generate_password_hash

    admin_hash = generate_password_hash("admin123")
    c.execute(
        "INSERT INTO users (name, email, password_hash, role, skill_level, interests, learning_goals, xp_points) VALUES (?,?,?,?,?,?,?,?)",
        ("Admin User", "admin@learn.com", admin_hash, "admin", "advanced", '["ai","coding"]', '["manage platform"]', 150),
    )

    conn.commit()
    conn.close()
    print("[OK] Database seeded with 11 courses, modules, quizzes, 70+ YouTube videos, and sample data!")


if __name__ == "__main__":
    seed_database()
