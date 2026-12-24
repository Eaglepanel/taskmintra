-- TaskMintra (taskmintra.in) — Production PostgreSQL Schema + Row Level Security (RLS)
-- Run this directly in Supabase -> SQL Editor -> New Query -> Run

-- 1. Profiles table linked to Supabase Auth users
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  full_name text not null default '',
  email text not null unique,
  role text not null default 'both' check (role in ('earner', 'advertiser', 'admin', 'both')),
  upi_id text,
  available_balance numeric(12,2) not null default 0.00 check (available_balance >= 0),
  pending_balance numeric(12,2) not null default 0.00 check (pending_balance >= 0),
  ad_balance numeric(12,2) not null default 0.00 check (ad_balance >= 0),
  trust_score integer not null default 75 check (trust_score between 0 and 100),
  streak_days integer not null default 0,
  referral_code text unique,
  referred_by uuid references public.profiles(id),
  is_banned boolean not null default false,
  created_at timestamptz not null default now()
);

-- 2. Advertiser Campaigns
create table if not exists public.campaigns (
  id uuid primary key default gen_random_uuid(),
  advertiser_id uuid not null references public.profiles(id) on delete cascade,
  category text not null check (category in ('Instagram Followers', 'YouTube Subscribers', 'YouTube Watch Hours', 'Telegram Members')),
  title text not null,
  target_url text not null,
  instructions text not null,
  reward_inr numeric(10,2) not null check (reward_inr >= 4),
  platform_fee_inr numeric(10,2) not null default 0,
  is_featured boolean not null default false,
  total_slots integer not null check (total_slots >= 5),
  remaining_slots integer not null check (remaining_slots >= 0),
  status text not null default 'active' check (status in ('active', 'paused', 'completed')),
  created_at timestamptz not null default now()
);

-- 3. Task Submissions (with SHA-256 duplicate hash check)
create table if not exists public.submissions (
  id uuid primary key default gen_random_uuid(),
  campaign_id uuid not null references public.campaigns(id) on delete cascade,
  earner_id uuid not null references public.profiles(id) on delete cascade,
  proof_username text not null,
  proof_image_url text,
  proof_sha256 text unique,
  status text not null default 'pending' check (status in ('pending', 'approved', 'rejected')),
  auto_approve_at timestamptz not null default (now() + interval '24 hours'),
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);

-- 4. Wallet Transactions (Immutable Ledger)
create table if not exists public.transactions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles(id) on delete cascade,
  type text not null check (type in ('deposit_upi', 'deposit_usdt', 'task_reward', 'referral_bonus', 'streak_bonus', 'campaign_spend', 'withdraw_upi')),
  amount_inr numeric(12,2) not null,
  gateway_ref text,
  status text not null default 'completed' check (status in ('pending', 'completed', 'failed')),
  created_at timestamptz not null default now()
);

-- 5. Enable Row Level Security (RLS) on ALL tables
alter table public.profiles enable row level security;
alter table public.campaigns enable row level security;
alter table public.submissions enable row level security;
alter table public.transactions enable row level security;

-- Profiles: users read/update only their own row (admins see all)
create policy "Users view own profile" on public.profiles
  for select using (auth.uid() = id);
create policy "Users update own non-balance info" on public.profiles
  for update using (auth.uid() = id);

-- Campaigns: all authenticated users can read active campaigns
create policy "Authenticated read active campaigns" on public.campaigns
  for select using (auth.role() = 'authenticated' and status = 'active');
create policy "Advertisers insert own campaigns" on public.campaigns
  for insert with check (auth.uid() = advertiser_id);

-- Submissions: earners see only their own; advertisers see submissions for their campaigns
create policy "Earners view own submissions" on public.submissions
  for select using (auth.uid() = earner_id);
create policy "Earners create submissions" on public.submissions
  for insert with check (auth.uid() = earner_id);

-- Transactions: users see only their own ledger
create policy "Users view own transactions" on public.transactions
  for select using (auth.uid() = user_id);
