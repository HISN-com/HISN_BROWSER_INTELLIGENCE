def detect_user_agent(user_agent):
    """
    Heuristic classification only.
    User-Agent strings can be spoofed.
    This function does not assess browser security.
    """
    ua = (user_agent or "").lower()

    if not ua:
        return {
            "browser": "UNKNOWN",
            "confidence": "NONE",
            "security_verdict": "NOT_ASSESSED"
        }

    if "firefox" in ua:
        name = "Firefox"
    elif "edg/" in ua:
        name = "Microsoft Edge"
    elif "opr/" in ua or "opera" in ua:
        name = "Opera"
    elif "brave" in ua:
        name = "Brave"
    elif "chrome/" in ua or "crios/" in ua:
        name = "Chromium-based browser"
    elif "safari" in ua:
        name = "Safari or WebKit-based browser"
    else:
        name = "UNKNOWN"

    return {
        "browser": name,
        "confidence": "HEURISTIC" if name != "UNKNOWN" else "NONE",
        "security_verdict": "NOT_ASSESSED"
    }
