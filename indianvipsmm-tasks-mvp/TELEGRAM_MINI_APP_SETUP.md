# TaskMintra Telegram Mini App Setup (5 Minutes)

एक ही कोड (`taskmintra.in`) को सीधे **Telegram Mini App** के रूप में चलाने के लिए:

## स्टेप 1: `@BotFather` पर नया बॉट बनाएँ
1. Telegram में **`@BotFather`** खोलें और `/newbot` भेजें।
2. नाम दें: `TaskMintra`
3. यूज़रनेम दें: `TaskMintraBot` (या जो उपलब्ध हो)
4. आपको एक **Bot Token** मिलेगा—उसे सुरक्षित रखें।

## स्टेप 2: Web App URL जोड़ें
1. `@BotFather` में `/mybots` भेजें → अपना बॉट चुनें → **Bot Settings → Menu Button → Configure menu button**।
2. URL डालें: **`https://taskmintra.in`**
3. Button Text डालें: **`Open TaskMintra`**

## स्टेप 3: टेस्ट करें
- अपने बॉट को Telegram में खोलें और **`Open TaskMintra`** दबाएँ।
- `index.html` में `telegram-web-app.js` पहले से जुड़ा है, इसलिए यह Telegram के अंदर एक नेटिव ऐप की तरह खुलेगा!
