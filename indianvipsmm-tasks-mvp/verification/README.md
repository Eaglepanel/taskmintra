# YouTube Subscriber Task Verification Setup

`verify_youtube_sub.py` दो तरीकों से YouTube सब्सक्राइबर टास्क वेरिफाई करता है:

## 1. ऑटोमैटिक वेरिफिकेशन (YouTube Data API v3 + Google OAuth — बेस्ट तरीका)
1. [Google Cloud Console](https://console.cloud.google.com/) पर प्रोजेक्ट बनाकर **YouTube Data API v3** Enable करें।
2. OAuth Consent Screen में यह scope जोड़ें:
   `https://www.googleapis.com/auth/youtube.readonly`
3. जब अर्नर Google से लॉग-इन करके **"Verify Subscription"** दबाता है, तो उसका `access_token` और टारगेट चैनल ID (`UC...`) इस स्क्रिप्ट को भेजें:
```bash
python3 verify_youtube_sub.py --token "<USER_OAUTH_TOKEN>" --channel-id "UCxxxxxxxx"
```
- `verified: true` → तुरंत **Auto-Approve** (`+₹12`, `+4% Trust Score`)
- `verified: false` → **Auto-Reject** (स्लॉट वापस खुलता है)

> **रिटेंशन चेक (बड़ा फायदा):** यही कॉल 7 दिन बाद दोबारा चलाकर पकड़ सकते हैं कि किस यूज़र ने पैसे लेने के बाद **Unsubscribe** कर दिया, और उसका Trust Score अपने आप घटा सकते हैं।

## 2. फ़ॉलबैक (Screenshot Duplicate Check)
अगर यूज़र OAuth नहीं देता, तो उसके स्क्रीनशॉट का **SHA-256 hash** चेक करके डुप्लीकेट इमेज ब्लॉक होती है:
```bash
python3 verify_youtube_sub.py --screenshot "/path/to/proof.png"
```

## अभी डेमो टेस्ट करें
```bash
python3 /Users/nitishmohan/indianvipsmm-tasks-mvp/verification/verify_youtube_sub.py --demo
```
