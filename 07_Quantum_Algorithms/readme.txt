# Deutsch's Algorithm (सेक्शन 7.2 - Thomas G. Wong)

### 1. समस्या क्या है? (The Problem)
हमारे पास एक ब्लैक-बॉक्स फंक्शन (Oracle) $f: \{0, 1\} \rightarrow \{0, 1\}$ है। इसके केवल दो ही प्रकार हो सकते हैं:
* **Constant (स्थिर):** या तो $f(0) = 0, f(1) = 0$ या फिर $f(0) = 1, f(1) = 1$ (दोनों इनपुट पर एक ही आउटपुट)।
* **Balanced (संतुलित):** या तो $f(0) = 0, f(1) = 1$ या फिर $f(0) = 1, f(1) = 0$ (दोनों इनपुट पर अलग-अलग आउटपुट)।

### 2. क्वांटम फायदा (Quantum Advantage)
* **Classical Computer:** यह जानने के लिए कि फंक्शन Constant है या Balanced, हमें कम से कम **2 बार** फंक्शन को कॉल करना पड़ता है ($f(0)$ और $f(1)$ दोनों चेक करने के लिए)।
* **Quantum Computer:** Superposition और Phase Kickback की मदद से यह केवल **1 ही बार (Single Query)** में सटीक उत्तर दे देता है।

### 3. परिणाम का नियम (Measurement Rule)
* यदि पहले Qubit (`q0`) को मापने पर **`0`** मिलता है $\rightarrow$ फंक्शन **Constant** है।
* यदि पहले Qubit (`q0`) को मापने पर **`1`** मिलता है $\rightarrow$ फंक्शन **Balanced** है।
