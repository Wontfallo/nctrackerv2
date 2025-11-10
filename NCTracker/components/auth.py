"""
Authentication Components for NCTracker
Login forms and auth-related UI
"""

import streamlit as st
from database import db


def show_login_form():
    """
    Display professional login form with dark mode styling
    """
    st.markdown(
        """
        <style>
        .login-hero {
            width: min(480px, 92%);
            margin: 3rem auto 2rem;
            padding: 2.2rem 2rem;
            border-radius: 18px;
            background: linear-gradient(140deg, #22376b 0%, #2f4581 55%, #1e2a52 100%);
            text-align: center;
            box-shadow: 0 18px 32px rgba(10, 16, 35, 0.4);
        }
        .login-hero__title {
            color: #f8fafc;
            font-size: 2.2rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            margin-bottom: 0.45rem;
        }
        .login-hero__subtitle {
            color: rgba(241, 245, 249, 0.85);
            font-size: 1rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }
        .login-card {
            width: min(420px, 92%);
            margin: 0 auto;
            padding: 2.4rem 2.1rem 2rem;
            border-radius: 18px;
            background: rgba(12, 19, 35, 0.95);
            border: 2px solid rgba(37, 53, 103, 0.85);
            box-shadow: 0 26px 44px rgba(5, 12, 30, 0.45);
        }
        @media (max-width: 600px) {
            .login-card { padding: 2.2rem 1.6rem 1.8rem; }
        }
        .login-card .login-header {
            text-align: center;
            margin-bottom: 1.75rem;
        }
        .login-card .login-header h2 {
            color: var(--color-text);
            font-size: 1.7rem;
            font-weight: 700;
            margin: 0;
        }
        .login-card .login-header p {
            color: var(--color-text-muted);
            margin-top: 0.45rem;
            font-size: 0.95rem;
            letter-spacing: 0.02em;
        }
        .login-card .stTextInput>div>div>input,
        .login-card .stTextArea>div>div>textarea,
        .login-card .stPassword>div>div>input {
            background: #0f172a !important;
            border: 1px solid rgba(148, 163, 184, 0.45) !important;
            color: var(--color-text) !important;
            border-radius: 10px !important;
            padding: 0.7rem 0.85rem !important;
            font-size: 1rem !important;
        }
        .login-card .stTextInput>div>div>input:focus,
        .login-card .stPassword>div>div>input:focus {
            border-color: rgba(129, 140, 248, 0.75) !important;
            box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.25) !important;
        }
        .login-card label {
            color: rgba(226, 232, 240, 0.82) !important;
            font-size: 0.78rem !important;
            text-transform: uppercase;
            letter-spacing: 0.12em;
            font-weight: 600 !important;
        }
        .login-card button[kind="primary"] {
            background: linear-gradient(135deg, #5a5be6 0%, #6a5be6 45%, #4338ca 100%) !important;
            border-radius: 12px !important;
            border: none !important;
            padding: 0.75rem 1rem !important;
            font-weight: 700 !important;
            font-size: 0.98rem !important;
            letter-spacing: 0.03em !important;
            box-shadow: 0 18px 30px rgba(53, 56, 179, 0.35) !important;
        }
        .login-card button[kind="primary"]:hover {
            filter: brightness(1.06) !important;
            box-shadow: 0 22px 36px rgba(53, 56, 179, 0.42) !important;
        }
        .credentials-card {
            width: min(420px, 92%);
            margin: 1.8rem auto 0;
            padding: 1.5rem 1.75rem;
            border-radius: 16px;
            background: rgba(10, 18, 34, 0.95);
            border: 2px solid rgba(37, 53, 103, 0.78);
            box-shadow: 0 22px 36px rgba(4, 11, 26, 0.35);
        }
        .credentials-card__header {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            margin-bottom: 1.1rem;
            color: #facc15;
            font-weight: 700;
            font-size: 1.05rem;
        }
        .credentials-card code {
            background: rgba(15, 23, 42, 0.9);
            border-radius: 6px;
            padding: 4px 9px;
            border: 1px solid rgba(148, 163, 184, 0.32);
            color: #38bdf8;
            padding: 4px 11px;
            border: 1px solid rgba(148, 163, 184, 0.22);
            display: block;
            margin-top: 1rem;
            color: var(--color-text-muted);
            font-style: italic;
            margin-top: 1.25rem;
            color: var(--color-text-muted);
            font-style: italic;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="login-hero">
            <div class="login-hero__title">NCTracker</div>
            <div class="login-hero__subtitle">Quality Non-Conformance Report System</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="login-card">', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="login-header">
            <h2>Sign in</h2>
            <p>Access your NCR dashboard</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Username",
            placeholder="Enter your username",
            key="login_username",
            help="Use your assigned username",
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            key="login_password",
            autocomplete="current-password",
            help="Enter your secure password",
        )

        submitted = st.form_submit_button(
            "� Sign In",
            type="primary",
            use_container_width=True,
        )

        if submitted:
            if username and password:
                user = db.authenticate_user(username, password)
                if user:
                    st.session_state.user = user
                    st.success(f"✅ Welcome back, {user['full_name']}!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password. Please try again.")
            else:
                st.warning("⚠️ Please enter both username and password")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        """
        <div class="credentials-card">
            <div class="credentials-card__header">🔑 Default Admin Account</div>
            <div style="line-height: 1.9; color: var(--color-text);">
                <div style="margin: 0.45rem 0;">
                    <strong>Username:</strong>
                    <code>admin</code>
                </div>
                <div style="margin: 0.45rem 0;">
                    <strong>Password:</strong>
                    <code>admin123</code>
                </div>
            </div>
            <small>🔒 Please change the password after first login for security.</small>
        </div>
        """,
        unsafe_allow_html=True,
    )


def logout():
    """Handle user logout"""
    if 'user' in st.session_state:
        del st.session_state.user
    if 'ncr_form_data' in st.session_state:
        del st.session_state.ncr_form_data
    if 'current_ncr' in st.session_state:
        del st.session_state.current_ncr
    st.success("✅ You have been logged out successfully")
    st.rerun()
