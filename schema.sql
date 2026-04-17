-- Ensure pgcrypto is enabled for uuid generation
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Table 1: Profiles
CREATE TABLE IF NOT EXISTS public.profiles (
    username TEXT PRIMARY KEY,
    xp INTEGER DEFAULT 0,
    level INTEGER DEFAULT 1,
    streak INTEGER DEFAULT 0,
    last_active TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Table 2: Quests
CREATE TABLE IF NOT EXISTS public.learning_quests (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT REFERENCES public.profiles(username) ON DELETE CASCADE,
    skill_name TEXT NOT NULL,
    plan_data JSONB NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Table 3: Chat Logs
CREATE TABLE IF NOT EXISTS public.chat_logs (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT REFERENCES public.profiles(username) ON DELETE CASCADE,
    skill_name TEXT NOT NULL,
    messages JSONB NOT NULL DEFAULT '[]'::jsonb,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Unique constraint for chat history to allow upserting correctly
ALTER TABLE public.chat_logs DROP CONSTRAINT IF EXISTS chat_logs_username_skill_name_key;
ALTER TABLE public.chat_logs ADD CONSTRAINT chat_logs_username_skill_name_key UNIQUE (username, skill_name);
