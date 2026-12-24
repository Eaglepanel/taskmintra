# TaskMintra Production Security Setup (Supabase — Free Tier)

यह गाइड `taskmintra.in` को **डेमो** से **असली Production Auth + Database Security** पर शिफ्ट करती है।

## स्टेप 1 — Free Supabase प्रोजेक्ट बनाएँ (2 मिनट)
1. [supabase.com](https://supabase.com/) पर फ्री अकाउंट बनाएँ → **New Project** → नाम: **`taskmintra`**, रीजन: **`Mumbai (ap-south-1)`**।
2. प्रोजेक्ट तैयार होते ही **SQL Editor → New Query** खोलें।
3. `supabase/schema.sql` का पूरा कोड कॉपी करके पेस्ट करें → **`Run`** दबाएँ।
   *(इससे `profiles`, `campaigns`, `submissions`, `transactions` टेबल्स और **Row Level Security (RLS)** अपने आप एक्टिव हो जाएँगे!)*

## स्टेप 2 — Auth चालू करें
1. **Authentication → Providers → Email** — Confirm Email चालू रखें।
2. **Google OAuth** — Google Cloud Console से Client ID/Secret डालें (इससे **YouTube Subscriber Verification** भी इसी लॉग-इन से हो जाएगा!)।
3. **Authentication → URL Configuration**:
   - Site URL: **`https://taskmintra.in`**
   - Redirect URLs: **`https://taskmintra.in/*`**

## स्टेप 3 — API Keys जोड़ें
1. **Project Settings → API** से **`Project URL`** और **`anon public key`** कॉपी करें।
2. *(कभी भी `service_role` key फ़्रंटएंड HTML में न डालें — वह सिर्फ़ Cloudflare Worker Secret / Backend में ही रहेगी!)*

## स्टेप 4 — Webhook Security (`Razorpay` / `2328.io`)
- पेमेंट मिलने पर बैलेंस **सीधे ब्राउज़र से कभी न बढ़ाएँ** — हमेशा **Cloudflare Worker Webhook** पर **HMAC Signature वेरिफाई** करके ही `available_balance` / `ad_balance` अपडेट करें।
