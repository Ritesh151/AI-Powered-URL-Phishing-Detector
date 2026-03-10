import re
from urllib.parse import urlparse

FEATURE_NAMES = [
    "url_length",
    "has_https",
    "dot_count",
    "slash_count",
    "has_at_symbol",
    "has_query_params",
    "domain_length",
    "has_suspicious_words",
]

def extract_features(url: str) -> list:
    """
    Extract features from URL for phishing detection.
    """
    features = []
    
    # URL length
    features.append(len(url))
    
    # Has HTTPS
    features.append(1 if url.startswith('https://') else 0)
    
    # Number of dots
    features.append(url.count('.'))
    
    # Number of slashes
    features.append(url.count('/'))
    
    # Has @ symbol
    features.append(1 if '@' in url else 0)
    
    # Has query parameters
    parsed = urlparse(url)
    features.append(1 if parsed.query else 0)
    
    # Domain length
    domain = parsed.netloc
    features.append(len(domain))
    
    # Has suspicious words
    suspicious_words = ['login', 'bank', 'secure', 'account', 'update']
    features.append(1 if any(word in url.lower() for word in suspicious_words) else 0)
    
    return features
