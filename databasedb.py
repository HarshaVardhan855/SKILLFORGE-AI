import streamlit as st
import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Ensure environment variables are loaded from .env
load_dotenv()

class SkillForgeDB:
    """
    Professional database manager for SkillForge AI.
    Handles user profiles, learning plans, and chat persistence.
    """
    
    def __init__(self):
        self.supabase: Client = self._init_connection()

    @staticmethod
    @st.cache_resource
    def _init_connection():
        """Connect to Supabase and cache the client."""
        # Try finding credentials in environment (.env) first
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        
        # If not in env, check st.secrets safely to avoid FileNotFoundError crash
        if not url or not key:
            try:
                if "SUPABASE_URL" in st.secrets:
                    url = st.secrets["SUPABASE_URL"]
                if "SUPABASE_KEY" in st.secrets:
                    key = st.secrets["SUPABASE_KEY"]
            except Exception:
                # File not found or other secret error
                pass
        
        if not url or not key:
            st.error("⚠️ Supabase credentials NOT found! Ensure SUPABASE_URL and SUPABASE_KEY are in your .env file.")
            return None
            
        return create_client(url, key)

    def is_configured(self):
        return self.supabase is not None

    # --- Profile Methods ---
    
    def load_profile(self, username: str):
        """Fetch user profile or create if new."""
        if not self.supabase: return None
        
        response = self.supabase.table("profiles").select("*").eq("username", username).execute()
        if response.data:
            return response.data[0]
        else:
            # Create new profile
            new_data = {"username": username, "xp": 0, "level": 1, "streak": 0}
            res = self.supabase.table("profiles").insert(new_data).execute()
            return res.data[0] if res.data else None

    def sync_profile(self, profile_data: dict):
        """Update XP, level, and streak in DB."""
        if not self.supabase: return
        self.supabase.table("profiles").upsert(profile_data).execute()

    # --- Quest/Plan Methods ---

    def save_plan(self, username: str, skill_name: str, plan_data: dict):
        """Save a new AI-generated learning plan."""
        if not self.supabase: return
        
        data = {
            "username": username,
            "skill_name": skill_name,
            "plan_data": plan_data,
            "is_active": True
        }
        # Mark other plans as inactive first (optional)
        self.supabase.table("learning_quests").update({"is_active": False}).eq("username", username).execute()
        self.supabase.table("learning_quests").insert(data).execute()

    def load_active_plan(self, username: str):
        """Load the most recent active plan for the user."""
        if not self.supabase: return None
        
        response = self.supabase.table("learning_quests") \
            .select("*") \
            .eq("username", username) \
            .eq("is_active", True) \
            .order("created_at", desc=True) \
            .limit(1) \
            .execute()
        
        return response.data[0] if response.data else None

    # --- Chat History Methods ---

    def save_chat(self, username: str, skill_name: str, messages: list):
        """Save chat history for the current skill."""
        if not self.supabase: return
        
        data = {
            "username": username,
            "skill_name": skill_name,
            "messages": messages
        }
        self.supabase.table("chat_logs").upsert(data, on_conflict="username,skill_name").execute()

    def load_chat(self, username: str, skill_name: str):
        """Fetch chat history."""
        if not self.supabase: return []
        
        response = self.supabase.table("chat_logs") \
            .select("messages") \
            .eq("username", username) \
            .eq("skill_name", skill_name) \
            .execute()
        
        return response.data[0]["messages"] if response.data else []
