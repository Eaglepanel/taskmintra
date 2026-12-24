# TaskMintra (`taskmintra.in`) — Complete Production Architecture & Launch Plan

एक **Two-Sided Micro-Task & Creator Engagement Marketplace** (`₹` INR + UPI) जिसमें सभी एडवांस ग्रोथ और सेफ़्टी फ़ीचर्स शामिल हैं।

## 1. Included Features (Live in `http://localhost:8080`)
### Earners
- **Trust Score & Levels (`Bronze` → `Silver` → `Gold`):** अप्रूवल पर स्कोर बढ़ता है, रिजेक्शन पर घटता है।
- **Daily Streak Bonus (`7/7 Days`):** लगातार टास्क करने पर +₹20 बोनस।
- **Weekly Top Earners Leaderboard**
- **Region & Language Filters** (`All India`, `Hindi`, `Delhi-NCR`, `Mumbai`)
- **24-Hour Auto-Approve Countdown**
- **Dispute / Appeal System:** रिजेक्ट हुए टास्क पर 1-क्लिक अपील।
- **UPI Withdraw (Min ₹100)** & **Referral Program (`₹15` after 3 verified tasks + `5%` lifetime commission, 1 account/device/UPI anti-fraud rules, 24h verification hold)**

### Advertisers
- **City / State / Language Targeting**
- **Featured / Pinned Campaign Upgrade (+₹199)**
- **25% Platform Commission Auto-Calculator**
- **Unified Wallet Sync** (`indianvipsmm.com` बैलेंस के साथ)
- **Live Campaign Progress Tracker**

### Admin & Security
- **AI / Duplicate Screenshot Hash Check (`DUPLICATE FLAG`)**
- **Dispute Resolution Queue**
- **Telegram Admin Alert Feed** (नए कैंपेन, विड्रॉल, डुप्लीकेट फ्लैग और अपील अलर्ट)

## 2. Production Tech Stack
- **Frontend:** Next.js (App Router) + Tailwind CSS (PWA)
- **Backend:** Next.js API Routes / Node.js (Express)
- **Database:** PostgreSQL (Supabase / Neon) with row-level wallet locking
- **Storage:** Cloudflare R2 (proof screenshots)
- **Payments & Payouts:** Razorpay / Cashfree UPI + **2328.io Auto USDT Crypto Gateway** (Advertiser Deposits) + RazorpayX / Cashfree Payouts (Earner UPI Withdrawals)
- **Cron Jobs:** Hourly job for 24-hour auto-approve & streak resets

## 3. Core Database Tables (v2)
1. `users` (`id`, `email`, `phone`, `role`, `upi_id`, `available_balance`, `pending_balance`, `ad_balance`, `trust_score`, `level`, `streak_days`, `referral_code`, `referred_by`, `is_banned`)
2. `campaigns` (`id`, `advertiser_id`, `type`, `target_region`, `is_featured`, `title`, `target_url`, `instructions`, `reward_inr`, `platform_fee_inr`, `total_slots`, `remaining_slots`, `status`)
3. `submissions` (`id`, `campaign_id`, `earner_id`, `proof_username`, `proof_image_url`, `proof_sha256`, `is_duplicate_flag`, `status`, `auto_approve_at`, `reviewed_at`)
4. `disputes` (`id`, `submission_id`, `earner_id`, `reason`, `status`, `resolved_at`)
5. `transactions` (`id`, `user_id`, `type`, `amount_inr`, `status`, `gateway_ref`, `created_at`)
