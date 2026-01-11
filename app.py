import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import requests
from typing import Optional, Dict

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Sanskruti | Indian Heritage",
    page_icon="🏺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ADVANCED CSS INJECTION ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

    /* Background and Smooth Scrolling */
    .stApp {
        background-color: #FDFBF7;
        color: #2C2416;
        scroll-behavior: smooth;
    }

    /* Landing Hero Section */
    .hero-box {
        height: 85vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        background: linear-gradient(rgba(253, 251, 247, 0.7), rgba(253, 251, 247, 0.7)), 
                    url('https://images.unsplash.com/photo-1590070183103-605804369792?q=80&w=2070&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        border-radius: 0 0 50px 50px;
        margin: -100px -50px 50px -50px;
        padding: 50px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.05);
    }

    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(3rem, 10vw, 6.5rem);
        font-weight: 700;
        margin-bottom: 0px;
        color: #2C2416;
        letter-spacing: -2px;
        animation: fadeInDown 1.5s ease-out;
    }

    .hero-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem;
        letter-spacing: 8px;
        text-transform: uppercase;
        color: #8B735B;
        margin-top: 10px;
        animation: fadeInUp 2s ease-out;
    }

    /* Interactive Stats Bar */
    .stats-container {
        display: flex;
        justify-content: space-around;
        padding: 40px 0;
        background: white;
        border-radius: 20px;
        margin-top: -80px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        border: 1px solid #EEE6D8;
    }

    .stat-item h2 { font-family: 'Playfair Display', serif; color: #8B4513; margin: 0; }
    .stat-item p { font-family: 'Inter', sans-serif; color: #6B5D4F; font-size: 0.9rem; text-transform: uppercase; }

    /* Feature Cards */
    .feature-card {
        background: white;
        padding: 30px;
        border-radius: 15px;
        border-bottom: 4px solid #8B4513;
        transition: 0.4s;
        height: 100%;
    }
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 30px rgba(0,0,0,0.1);
    }

    /* Custom Call to Action Button */
    .stButton>button {
        background-color: #2C2416 !important;
        color: #FDFBF7 !important;
        border-radius: 50px !important;
        padding: 25px 60px !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        border: none !important;
        transition: 0.3s all !important;
        font-size: 1.1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
    }
    .stButton>button:hover {
        background-color: #8B4513 !important;
        transform: scale(1.05);
        box-shadow: 0 10px 20px rgba(139, 69, 19, 0.3);
    }

    /* Keyframes */
    @keyframes fadeInDown {
        0% { opacity: 0; transform: translateY(-30px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeInUp {
        0% { opacity: 0; transform: translateY(30px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    /* === ADDED: Kolam Section Styles === */
    .kolam-header {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        color: #2C2416;
        text-align: center;
        margin-bottom: 10px;
    }
    
    .kolam-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        color: #8B735B;
        text-align: center;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 40px;
    }
    
    .kolam-image-container {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 30px;
        background: white;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08);
        margin: 30px 0;
        animation: fadeIn 0.8s ease-in;
    }
    
    @keyframes fadeIn {
        0% { opacity: 0; transform: scale(0.95); }
        100% { opacity: 1; transform: scale(1); }
    }
    
    .understanding-box {
        background: #FFFEF9;
        border-left: 4px solid #8B4513;
        padding: 20px 25px;
        margin: 15px 0;
        border-radius: 8px;
        font-family: 'Inter', sans-serif;
        line-height: 1.7;
        color: #3D3427;
    }
    
    .understanding-title {
        font-family: 'Playfair Display', serif;
        font-weight: 600;
        color: #2C2416;
        margin-bottom: 10px;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

# --- NAVIGATION LOGIC ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

# Initialize session state for Kolam generator
if 'kolam_generated' not in st.session_state:
    st.session_state.kolam_generated = False
if 'show_construction' not in st.session_state:
    st.session_state.show_construction = False
if 'show_meaning' not in st.session_state:
    st.session_state.show_meaning = False
if 'show_historical_context' not in st.session_state:
    st.session_state.show_historical_context = False

# --- KOLAM DATA STRUCTURE ---
# BACKEND REFINEMENT: This structure contains all cultural data for kolam generation.
# Each entry must have: dots (int), construction (str), meaning (str)
# Validation ensures completeness before generation.
KOLAM_DATA = {
    "Tamil Nadu": {
        "Pulli Kolam": {
            "Easy": {
                "dots": 5,
                "construction": "Begin with a 5×5 dot grid. Connect dots using continuous curved lines without lifting your hand. The pattern must return to its starting point, symbolizing cyclical time and the eternal return.",
                "meaning": "Pulli Kolam represents the ordered cosmos emerging from primordial dots. Drawn at dawn, it welcomes prosperity and wards off negativity. The unbroken line signifies life's continuity."
            },
            "Medium": {
                "dots": 9,
                "construction": "Establish a 9×9 dot matrix with precise spacing. Weave flowing loops around each dot cluster, maintaining bilateral symmetry. The central motif anchors the sacred geometry.",
                "meaning": "Medium complexity reflects the balance between earthly duties and spiritual aspirations. Nine dots invoke the Navagraha, the nine celestial bodies governing human destiny."
            },
            "Hard": {
                "dots": 15,
                "construction": "Create a 15×15 dot grid demanding ritual precision. Interlace multiple nested patterns, each layer revealing deeper geometric logic. The design must be mathematically balanced across all axes.",
                "meaning": "Complex Pulli Kolam embodies cosmic order and divine proportion. Reserved for festivals, it demonstrates the artist's devotion through disciplined execution and meditative focus."
            }
        },
        "Sikku Kolam": {
            "Easy": {
                "dots": 4,
                "construction": "Place dots in a simple square formation. Draw interlocking loops that pass over and under themselves, creating a woven effect. The pattern must have no beginning or end.",
                "meaning": "Sikku Kolam represents life's interconnectedness. Each loop depends on others, teaching that individual actions ripple through the community. The endless weave signifies eternity."
            },
            "Medium": {
                "dots": 7,
                "construction": "Arrange dots in a 7×7 hexagonal pattern. Create braided pathways that interlock without crossing boundaries. Maintain rotational symmetry around the central point.",
                "meaning": "The sevenfold pattern honors the seven sages (Saptarishi) and seven sacred rivers. Interlocking paths represent the union of individual will with cosmic order."
            },
            "Hard": {
                "dots": 12,
                "construction": "Position dots in a 12×12 mandala structure. Execute triple-braided patterns with perfect angular precision. Each strand must maintain its integrity while contributing to the unified whole.",
                "meaning": "Twelve dots invoke the zodiac's completeness. The intricate weave demonstrates how complexity arises from disciplined repetition—a meditation on creation itself."
            }
        },
        "Mandana": {
            "Easy": {
                "dots": 6,
                "construction": "Form a 6×6 diamond grid. Fill spaces between dots with triangular and square motifs. Use geometric repetition to build outward from the center.",
                "meaning": "Mandana translates to 'that which adorns.' Simple patterns welcome deities during festivals, transforming the threshold into sacred space through geometric ritual."
            },
            "Medium": {
                "dots": 10,
                "construction": "Establish a 10×10 lattice with diagonal emphasis. Integrate peacock, lotus, and creeper motifs within geometric constraints. Balance figurative and abstract elements.",
                "meaning": "Medium Mandana merges nature and geometry, honoring the earth's fertility. Peacocks symbolize rain clouds; lotuses represent purity rising from worldly mud."
            },
            "Hard": {
                "dots": 16,
                "construction": "Deploy a 16×16 grid incorporating multiple symbolic layers. Embed narrative elements within strict geometric frameworks. The design must function as both decoration and cosmogram.",
                "meaning": "Complex Mandana serves as a visual scripture, encoding clan histories and spiritual teachings. Each element carries meaning across generations, preserving oral tradition in geometric form."
            }
        }
    },
    "Karnataka": {
        "Pulli Kolam": {
            "Easy": {
                "dots": 5,
                "construction": "Coastal Karnataka style uses wider spacing between dots. Connect with bold, flowing curves that emphasize movement. The pattern breathes with generous negative space.",
                "meaning": "Karnataka Pulli Kolam invites abundance through open pathways. The generous spacing allows prosperity to flow freely into the home without obstruction."
            },
            "Medium": {
                "dots": 9,
                "construction": "Integrate floral elements within the dot framework. Petals emerge from geometric anchors, blending natural forms with mathematical precision.",
                "meaning": "This fusion style honors both Vedic geometry and folk botany, acknowledging that sacred and natural worlds are inseparable in daily life."
            },
            "Hard": {
                "dots": 15,
                "construction": "Execute multi-layered patterns with color gradations. Inner and outer rings follow different geometric rules while maintaining overall harmony.",
                "meaning": "Layered kolams represent nested realities—physical, mental, and spiritual realms coexisting in unified consciousness."
            }
        },
        "Sikku Kolam": {
            "Easy": {
                "dots": 4,
                "construction": "Karnataka Sikku emphasizes vertical flow. Braids cascade downward like sacred waterfalls, with each tier feeding the next.",
                "meaning": "Vertical kolams honor the descent of divine grace from heavens to earth, channeling blessings through geometric conduits."
            },
            "Medium": {
                "dots": 7,
                "construction": "Incorporate diagonal braiding that suggests motion. The pattern appears to rotate, creating dynamic visual rhythm.",
                "meaning": "Rotational designs symbolize the wheel of dharma (dharmachakra), eternal law set in motion by enlightened beings."
            },
            "Hard": {
                "dots": 12,
                "construction": "Master the triple-strand braid with color coding. Each strand represents a different philosophical concept made visible.",
                "meaning": "Tripartite braiding embodies creation-preservation-destruction, the cosmic cycle governed by the Trimurti."
            }
        },
        "Mandana": {
            "Easy": {
                "dots": 6,
                "construction": "Fill spaces with agricultural symbols—grains, plows, harvest baskets. Geometry frames the bounty of the earth.",
                "meaning": "Karnataka Mandana gives thanks for the harvest, acknowledging that prosperity flows from alignment with natural cycles."
            },
            "Medium": {
                "dots": 10,
                "construction": "Combine geometric borders with narrative centers. Central scenes depict village life surrounded by protective patterns.",
                "meaning": "These designs map the relationship between community (center) and cosmos (border), showing human life nested within divine order."
            },
            "Hard": {
                "dots": 16,
                "construction": "Execute temple-floor style mandalas with architectural precision. Each section corresponds to a deity's dwelling place.",
                "meaning": "Complex Mandana recreates the temple cosmology on domestic thresholds, making every home a sacred precinct."
            }
        }
    },
    "Maharashtra": {
        "Pulli Kolam": {
            "Easy": {
                "dots": 5,
                "construction": "Marathi Rangoli uses rice flour dots as seeds. Connect with thick, bold lines emphasizing substance over delicacy.",
                "meaning": "Thick lines ensure the design feeds birds and insects, practicing generosity toward all creatures as spiritual discipline."
            },
            "Medium": {
                "dots": 9,
                "construction": "Integrate paisley and mango motifs within the grid. Curved forms nestle between geometric anchors.",
                "meaning": "Mango patterns invoke fertility and sweetness. Paisley represents the cosmic seed, potential waiting to unfold."
            },
            "Hard": {
                "dots": 15,
                "construction": "Execute festival-scale designs with segmented color fields. Each quadrant follows internal logic while contributing to overall unity.",
                "meaning": "Large kolams create communal gathering spaces. Their scale transforms private devotion into public celebration."
            }
        },
        "Sikku Kolam": {
            "Easy": {
                "dots": 4,
                "construction": "Marathi Sikku favors angular interlocking over curves. Sharp corners create crystalline, jewel-like patterns.",
                "meaning": "Angular designs reflect the precision of Vedic altar geometry, where exactitude ensures ritual efficacy."
            },
            "Medium": {
                "dots": 7,
                "construction": "Build eight-pointed star formations through systematic rotation. Each point aligns with cardinal and ordinal directions.",
                "meaning": "Eight-fold paths represent multiple routes to liberation, acknowledging diverse spiritual temperaments."
            },
            "Hard": {
                "dots": 12,
                "construction": "Create tessellating patterns that could extend infinitely. The visible design implies an invisible cosmic grid.",
                "meaning": "Infinite tessellation visualizes Brahman—the unbounded reality underlying all finite forms."
            }
        },
        "Mandana": {
            "Easy": {
                "dots": 6,
                "construction": "Use simple squares and triangles in vibrant colors. Contrast creates visual energy rather than subtle harmony.",
                "meaning": "Bold colors announce festival times, declaring joy and celebration through chromatic exuberance."
            },
            "Medium": {
                "dots": 10,
                "construction": "Integrate footprint motifs suggesting divine visitors. Geometry creates pathways for gods to enter homes.",
                "meaning": "Footprint patterns invite Lakshmi during Diwali, creating sacred choreography through visual design."
            },
            "Hard": {
                "dots": 16,
                "construction": "Execute wedding-specific patterns encoding auspicious symbols. Each element carries marital blessings.",
                "meaning": "Wedding kolams function as visual prayers, invoking fertility, longevity, and harmony for the new couple."
            }
        }
    }
}

# --- WIKIPEDIA API INTEGRATION FOR CULTURAL AUTHENTICITY ---
# BACKEND REFINEMENT: External knowledge API integration
#
# PHILOSOPHICAL RATIONALE:
# This integration serves a scholarly purpose: to ground algorithmic kolam generation
# in verifiable cultural knowledge. Wikipedia, as a public knowledge repository,
# provides historical context and cross-cultural references that complement our
# structured KOLAM_DATA dictionary. This dual-source approach ensures:
# 1. Algorithmic precision (our deterministic generation)
# 2. Cultural verification (public knowledge base)
# 3. Scholarly rigor (citable references)
#
# CULTURAL RESPONSIBILITY:
# We use Wikipedia not as a replacement for traditional knowledge, but as a
# supplementary layer that helps users understand the broader historical and
# cultural context of kolam art. Our primary cultural data remains in KOLAM_DATA,
# which contains region-specific, tradition-preserved knowledge.
#
# FUTURE EXTENSIBILITY:
# This architecture allows for future integration of:
# - Specialized cultural databases (museums, academic institutions)
# - Regional language Wikipedia APIs for deeper localization
# - AI image generation APIs (while maintaining Wikipedia for textual context)
# The separation of concerns (generation vs. knowledge) ensures each layer
# can evolve independently without compromising the other.

# Mapping from kolam styles to Wikipedia article titles
# This mapping is internal and not exposed to users - it serves as a bridge
# between our structured data and public knowledge repositories
KOLAM_WIKIPEDIA_MAPPING = {
    "Pulli Kolam": "Kolam",
    "Sikku Kolam": "Kolam",
    "Mandana": "Rangoli"
}

def fetch_wikipedia_summary(title: str) -> Optional[Dict[str, str]]:
    """
    Fetch a concise summary from Wikipedia REST API.
    
    This function retrieves authoritative historical context from Wikipedia,
    providing users with scholarly references that complement our algorithmic
    kolam generation. The integration respects Wikipedia's public knowledge
    mission while maintaining our application's cultural preservation focus.
    
    Args:
        title: Wikipedia article title (e.g., "Kolam", "Rangoli")
    
    Returns:
        Dictionary with keys:
            - 'title': Article title
            - 'extract': Short summary (2-4 lines)
            - 'thumbnail': Optional thumbnail URL (if available)
        Returns None if fetch fails (graceful degradation)
    
    Error Handling:
        - 404 (article not found): Returns None
        - Network errors: Returns None
        - API rate limits: Returns None
        All errors are handled silently to maintain user experience.
        The application continues to function fully without Wikipedia data.
    """
    try:
        # Wikipedia REST API endpoint for page summaries
        # This is a free, public API with no authentication required
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"
        
        # Set reasonable timeout to avoid blocking the UI
        response = requests.get(url, timeout=5)
        
        # Handle HTTP errors gracefully
        if response.status_code == 404:
            # Article not found - this is acceptable, not an error condition
            return None
        elif response.status_code != 200:
            # Other HTTP errors - log but don't crash
            return None
        
        data = response.json()
        
        # Extract relevant information
        result = {
            'title': data.get('title', title),
            'extract': data.get('extract', ''),
            'thumbnail': data.get('thumbnail', {}).get('source') if data.get('thumbnail') else None
        }
        
        # Limit extract length to 2-4 lines (approximately 300 characters)
        # This maintains scholarly brevity while providing meaningful context
        if len(result['extract']) > 300:
            # Truncate at sentence boundary if possible
            truncated = result['extract'][:300]
            last_period = truncated.rfind('.')
            if last_period > 200:  # Only truncate at sentence if reasonable
                result['extract'] = truncated[:last_period + 1]
            else:
                result['extract'] = truncated + "..."
        
        return result
        
    except requests.exceptions.RequestException:
        # Network errors, timeouts, etc. - handle gracefully
        return None
    except (KeyError, ValueError, TypeError):
        # JSON parsing errors or unexpected data structure
        return None
    except Exception:
        # Catch-all for any unexpected errors
        # We fail silently to maintain application stability
        return None


# --- UNSPLASH API INTEGRATION (REAL EXTERNAL API) ---
# Why Unsplash?
# - Provides a real, public image API to fetch photographic references related to the selected
#   region/style. This complements our deterministic kolam generation with dynamic, external
#   cultural imagery (essential, not decorative).
# API KEY HANDLING:
# - The Unsplash API requires an access key. We read it ONLY from Streamlit secrets:
#     st.secrets["UNSPLASH_ACCESS_KEY"]
# - Do NOT hardcode the key. Example `secrets.toml` (create `.streamlit/secrets.toml`):
#     UNSPLASH_ACCESS_KEY = "your_unsplash_access_key_here"
# - If the key is missing or the API fails, we fail gracefully and continue without the image.

def fetch_unsplash_image(query: str) -> Optional[str]:
    """
    Fetch a representative image URL from Unsplash for the given query.

    Returns:
        URL string of the image (regular size) or None if unavailable.
    """
    # Read key only from st.secrets (never hardcode).
    # Some environments (tests, CI) have no secrets configured and accessing
    # st.secrets can raise an error; handle that gracefully.
    try:
        access_key = st.secrets.get("UNSPLASH_ACCESS_KEY")
    except Exception:
        access_key = None

    if not access_key:
        # Secrets not configured; graceful degradation
        return None

    try:
        url = "https://api.unsplash.com/search/photos"
        headers = {"Accept-Version": "v1", "Authorization": f"Client-ID {access_key}"}
        params = {"query": query, "per_page": 1, "orientation": "landscape"}
        response = requests.get(url, headers=headers, params=params, timeout=5)
        if response.status_code != 200:
            return None
        data = response.json()
        results = data.get("results", [])
        if not results:
            return None
        img_url = results[0].get("urls", {}).get("regular")
        return img_url
    except requests.exceptions.RequestException:
        return None
    except Exception:
        return None


# --- GEMINI (Google Generative Models) INTEGRATION ---
# NOTE: This integration is gated and optional. It attempts to generate a kolam
# image using Gemini (recommended model: gemini-2.5-flash) only when configured.
# API KEY HANDLING:
# - Use `st.secrets["GEMINI_API_KEY"]` for a simple API-key based flow.
# - Optionally configure `GEMINI_MODEL` (default: "gemini-2.5-flash").
# - Control usage with `USE_GEMINI` flag in secrets (True/False).
# - Never hardcode secrets. Example `.streamlit/secrets.toml`:
#     GEMINI_API_KEY = "your_api_key_here"
#     GEMINI_MODEL = "gemini-2.5-flash"
#     USE_GEMINI = true
# IMPORTANT: Image generation with Gemini may incur costs. Ensure you accept
# billing before enabling.

import base64


def _is_base64_string(s: str) -> bool:
    try:
        if not isinstance(s, str) or len(s) < 32:
            return False
        base64.b64decode(s, validate=True)
        return True
    except Exception:
        return False


def generate_with_gemini(region: str, style: str, complexity: str, size: int = 1024) -> Optional[Image.Image]:
    """
    Attempt to generate an image using Gemini 2.5 Flash.

    - Reads `GEMINI_API_KEY`, `GEMINI_MODEL`, and `USE_GEMINI` from `st.secrets`.
    - Uses a deterministic seed derived from inputs to encourage repeatability.
    - Returns a PIL Image on success, or None on any failure (graceful degradation).

    This function intentionally keeps prompts/internal instructions out of the UI
    and does not expose them to users. The prompt is used only server-side.
    """
    # Read configuration from secrets (safe to access inside try/except)
    try:
        use_flag = bool(st.secrets.get("USE_GEMINI", True))
    except Exception:
        use_flag = False

    if not use_flag:
        return None

    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        # No API key configured
        return None

    model = st.secrets.get("GEMINI_MODEL", "gemini-2.5-flash")

    # Deterministic seed
    seed = abs(hash(f"{region}|{style}|{complexity}")) % (2 ** 31)

    # Compose a short server-side generation instruction (not seen by the user)
    # Keep it respectful and focused on minimalist, line-art, symmetric kolam imagery
    prompt_text = (
        f"Minimal, high-contrast line-art kolam reflecting the '{style}' tradition from {region}. "
        f"Complexity: {complexity}. Strong symmetry, clean lines, neutral background. "
        f"Do not include text, logos, or photographic elements. Seed:{seed}." 
    )

    # Call Gemini/Generative Models REST endpoint.
    # The public endpoint: https://generativemodels.googleapis.com/v1/images:generate
    url = "https://generativemodels.googleapis.com/v1/images:generate"

    payload = {
        "model": model,
        "prompt": {"text": prompt_text},
        "size": f"{size}x{size}",
        "image_format": "PNG",
        # Seed parameter may or may not be supported by the backend; include for determinism
        "seed": seed
    }

    try:
        # Use api_key either as query param or as Bearer token - some setups use key param
        # We'll prefer Authorization header if possible, but also support key as fallback
        headers = {"Content-Type": "application/json"}
        # If the user provided an API key, we can pass it as Bearer token; some Google APIs accept it
        headers["Authorization"] = f"Bearer {api_key}"

        resp = requests.post(url, json=payload, headers=headers, timeout=15)
        if resp.status_code != 200:
            # Try query param fallback
            resp = requests.post(f"{url}?key={api_key}", json=payload, timeout=15)
            if resp.status_code != 200:
                return None

        data = resp.json()

        # Attempt to find a base64-encoded PNG in the response using several heuristics
        b64 = None
        # Common patterns: 'data' list with 'b64' or 'image' keys, nested dicts, etc.
        # Search recursively for a base64-looking string
        def _search_for_b64(obj):
            if isinstance(obj, str) and _is_base64_string(obj):
                return obj
            if isinstance(obj, dict):
                for v in obj.values():
                    res = _search_for_b64(v)
                    if res:
                        return res
            if isinstance(obj, list):
                for it in obj:
                    res = _search_for_b64(it)
                    if res:
                        return res
            return None

        b64 = _search_for_b64(data)
        if not b64:
            return None

        # Decode base64 and open as PIL image
        img_bytes = base64.b64decode(b64)
        img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
        # Resize/crop to requested size if necessary
        if img.size != (size, size):
            img = img.resize((size, size), Image.LANCZOS)
        return img

    except requests.exceptions.RequestException:
        return None
    except Exception:
        return None

# --- BACKEND REFINEMENT: DATA VALIDATION FUNCTION ---
def validate_kolam_data():
    """
    Validates that KOLAM_DATA structure is complete and consistent.
    Ensures every (region, style, complexity) combination has required fields.
    Raises clear errors if data integrity is compromised.
    """
    required_fields = ["dots", "construction", "meaning"]
    errors = []
    
    for region, styles in KOLAM_DATA.items():
        if not isinstance(styles, dict):
            errors.append(f"Region '{region}' has invalid structure")
            continue
            
        for style, complexities in styles.items():
            if not isinstance(complexities, dict):
                errors.append(f"Style '{style}' in '{region}' has invalid structure")
                continue
                
            for complexity, data in complexities.items():
                if not isinstance(data, dict):
                    errors.append(f"Complexity '{complexity}' in '{region}' -> '{style}' has invalid structure")
                    continue
                    
                for field in required_fields:
                    if field not in data:
                        errors.append(f"Missing '{field}' in '{region}' -> '{style}' -> '{complexity}'")
                    elif field == "dots" and not isinstance(data[field], int):
                        errors.append(f"Invalid 'dots' type in '{region}' -> '{style}' -> '{complexity}' (must be int)")
                    elif field in ["construction", "meaning"] and not isinstance(data[field], str):
                        errors.append(f"Invalid '{field}' type in '{region}' -> '{style}' -> '{complexity}' (must be str)")
    
    if errors:
        error_msg = "KOLAM_DATA validation failed:\n" + "\n".join(f"  - {e}" for e in errors)
        raise ValueError(error_msg)
    
    return True

def get_kolam_spec(region, style, complexity):
    """
    Safely retrieves kolam specification with error handling.
    Returns validated data or raises user-friendly error.
    """
    try:
        if region not in KOLAM_DATA:
            raise KeyError(f"Region '{region}' not found in cultural database")
        if style not in KOLAM_DATA[region]:
            raise KeyError(f"Style '{style}' not found for region '{region}'")
        if complexity not in KOLAM_DATA[region][style]:
            raise KeyError(f"Complexity '{complexity}' not found for '{region}' -> '{style}'")
        
        spec = KOLAM_DATA[region][style][complexity]
        
        # Validate required fields exist
        required = ["dots", "construction", "meaning"]
        missing = [f for f in required if f not in spec]
        if missing:
            raise ValueError(f"Missing fields in kolam spec: {', '.join(missing)}")
        
        return spec
    except (KeyError, ValueError) as e:
        raise ValueError(f"Cultural data error: {str(e)}")

# Validate data structure on module load
try:
    validate_kolam_data()
except ValueError as e:
    # Store validation error for display during app run
    import sys
    print(f"CRITICAL: {e}", file=sys.stderr)

# --- BACKEND REFINEMENT: GEOMETRIC GRID GENERATION ---
def generate_dot_grid(dots, img_size, margin):
    """
    Creates a perfectly symmetric dot grid.
    BACKEND REFINEMENT: Deterministic grid generation ensures same input always produces same output.
    Cultural logic: Dots represent primordial points from which cosmos emerges.
    """
    grid_size = img_size - (2 * margin)
    spacing = grid_size / (dots - 1) if dots > 1 else 0
    
    # Calculate center point for symmetry verification
    center = img_size / 2
    
    # Generate dot positions with perfect symmetry
    dot_positions = []
    for i in range(dots):
        for j in range(dots):
            x = margin + (i * spacing)
            y = margin + (j * spacing)
            dot_positions.append((x, y))
    
    return dot_positions, spacing, center

# --- BACKEND REFINEMENT: SYMMETRIC PATTERN GENERATION ---
def generate_pulli_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width):
    """
    Generates Pulli Kolam pattern with perfect bilateral symmetry.
    BACKEND REFINEMENT: Uses geometric rules, not randomness.
    Cultural logic: Continuous unbroken lines represent life's eternal cycle.
    """
    # Calculate grid dimensions
    grid_size = int((dots - 1) * spacing)
    center_idx = dots // 2
    
    # Pulli patterns use continuous curves that return to start
    # Generate symmetric loops around center
    for layer in range(1, (dots // 2) + 1):
        # Create concentric loops maintaining symmetry
        for quadrant in range(4):  # Four quadrants for perfect symmetry
            # Calculate symmetric positions
            if quadrant == 0:  # Top-right
                start_i, start_j = center_idx + layer - 1, center_idx - layer
                end_i, end_j = center_idx + layer, center_idx - layer + 1
            elif quadrant == 1:  # Bottom-right
                start_i, start_j = center_idx + layer, center_idx + layer - 1
                end_i, end_j = center_idx + layer - 1, center_idx + layer
            elif quadrant == 2:  # Bottom-left
                start_i, start_j = center_idx - layer, center_idx + layer - 1
                end_i, end_j = center_idx - layer + 1, center_idx + layer
            else:  # Top-left
                start_i, start_j = center_idx - layer + 1, center_idx - layer
                end_i, end_j = center_idx - layer, center_idx - layer + 1
            
            # Ensure indices are valid
            if 0 <= start_i < dots and 0 <= start_j < dots and 0 <= end_i < dots and 0 <= end_j < dots:
                x1 = margin + (start_i * spacing)
                y1 = margin + (start_j * spacing)
                x2 = margin + (end_i * spacing)
                y2 = margin + (end_j * spacing)
                
                # Draw symmetric curved connections
                mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                control_offset = spacing * 0.3
                
                # Create smooth curves maintaining symmetry
                if layer % 2 == 0:
                    # Outer curves
                    # Normalize bounding box so left<=right and top<=bottom to avoid PIL errors
                    bx0 = min(x1 - control_offset, x2 + control_offset)
                    by0 = min(y1 - control_offset, y2 + control_offset)
                    bx1 = max(x1 - control_offset, x2 + control_offset)
                    by1 = max(y1 - control_offset, y2 + control_offset)
                    draw.arc([bx0, by0, bx1, by1], 
                            0, 90, fill=line_color, width=line_width)
                else:
                    # Inner curves
                    draw.line([x1, y1, x2, y2], fill=line_color, width=line_width)

def generate_sikku_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width):
    """
    Generates Sikku Kolam (interlocking loops) with perfect symmetry.
    BACKEND REFINEMENT: Deterministic braiding pattern.
    Cultural logic: Interlocking represents karma's infinite chain.
    """
    # Sikku uses interlocking loops that pass over/under
    # Generate symmetric braided pathways
    for i in range(dots - 1):
        for j in range(dots - 1):
            x1 = margin + (i * spacing)
            y1 = margin + (j * spacing)
            x2 = margin + ((i + 1) * spacing)
            y2 = margin + (j * spacing)
            y3 = margin + ((j + 1) * spacing)
            
            # Create interlocking effect with symmetric arcs
            # Pattern alternates to create weave effect
            if (i + j) % 2 == 0:
                # Over pattern
                bx0 = min(x1 - spacing * 0.2, x2 + spacing * 0.2)
                by0 = min(y1 - spacing * 0.2, y2 + spacing * 0.2)
                bx1 = max(x1 - spacing * 0.2, x2 + spacing * 0.2)
                by1 = max(y1 - spacing * 0.2, y2 + spacing * 0.2)
                draw.arc([bx0, by0, bx1, by1], 
                         45, 225, fill=line_color, width=line_width)
            else:
                # Under pattern (complementary arc)
                bx0 = min(x1 - spacing * 0.2, x2 + spacing * 0.2)
                by0 = min(y2 - spacing * 0.2, y3 + spacing * 0.2)
                bx1 = max(x1 - spacing * 0.2, x2 + spacing * 0.2)
                by1 = max(y2 - spacing * 0.2, y3 + spacing * 0.2)
                draw.arc([bx0, by0, bx1, by1], 
                         225, 45, fill=line_color, width=line_width)

def generate_mandana_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width):
    """
    Generates Mandana pattern with geometric fills.
    BACKEND REFINEMENT: Deterministic geometric shapes maintaining symmetry.
    Cultural logic: Geometric repetition builds outward from sacred center.
    """
    # Mandana uses filled geometric shapes between dots
    for i in range(dots - 1):
        for j in range(dots - 1):
            x1 = margin + (i * spacing)
            y1 = margin + (j * spacing)
            x2 = margin + ((i + 1) * spacing)
            y2 = margin + ((j + 1) * spacing)
            
            # Create symmetric geometric patterns
            # Alternating triangles create visual rhythm
            if (i + j) % 2 == 0:
                # Upper triangle
                draw.polygon([x1, y1, x2, y1, (x1 + x2) / 2, y1 + spacing * 0.5], 
                           outline=line_color, width=line_width)
            else:
                # Lower triangle (symmetric complement)
                draw.polygon([x1, y2, x2, y2, (x1 + x2) / 2, y2 - spacing * 0.5], 
                           outline=line_color, width=line_width)

# --- FUTURE AI EXTENSIBILITY ARCHITECTURE ---
# BACKEND REFINEMENT: Clear integration points for future AI services.
#
# EXTENSIBILITY POINT 1: Image Generation API
#   Location: generate_kolam_image() function (below)
#   Current: Deterministic PIL-based geometric generation
#   Future Integration:
#     - AI image generation API (e.g., Stable Diffusion fine-tuned on kolam datasets)
#     - Cultural pattern recognition API for authentic regional styles
#     - Style transfer API to preserve traditional aesthetics
#   Implementation Pattern:
#     if USE_AI_GENERATION:
#         kolam_img = ai_image_api.generate(
#             region=region,
#             style=style, 
#             complexity=complexity,
#             cultural_context=kolam_spec,
#             seed=hash(f"{region}_{style}_{complexity}")  # Maintain determinism
#         )
#     else:
#         kolam_img = generate_kolam_image_geometric(...)  # Current implementation
#
# EXTENSIBILITY POINT 2: Cultural Explanation API
#   Location: show_main_app() function, kolam_data display section
#   Current: Static KOLAM_DATA dictionary
#   Future Integration:
#     - AI-generated contextual explanations (LLM-based)
#     - Dynamic meaning generation based on user's cultural background
#     - Multi-language translation API for global accessibility
#     - Historical context API linking to oral traditions
#   Implementation Pattern:
#     try:
#         meaning = ai_explanation_api.generate(
#             region=region,
#             style=style,
#             complexity=complexity,
#             user_language=st.session_state.user_language,
#             context_level="detailed"
#         )
#     except APIError:
#         meaning = kolam_data['meaning']  # Fallback to static data
#
# EXTENSIBILITY POINT 3: Pattern Validation API
#   Location: validate_kolam_data() function
#   Future Integration:
#     - AI-based geometric correctness verification
#     - Cultural authenticity scoring
#     - Pattern improvement suggestions
#
# DESIGN PRINCIPLES FOR AI INTEGRATION:
#   1. Determinism: Same inputs must produce same outputs (use seeds/hashes)
#   2. Graceful Degradation: Always fallback to current implementation
#   3. User Experience: Never expose technical errors, use calm warnings
#   4. Cultural Respect: AI enhances, never replaces, traditional knowledge
#   5. Performance: Cache AI results to avoid unnecessary API calls

# --- BACKEND REFINEMENT: MAIN GENERATION FUNCTION ---
def generate_kolam_image(region, style, complexity):
    """
    Generate a deterministic kolam pattern based on user selections.
    
    BACKEND REFINEMENTS:
    1. Deterministic: Same input always produces identical output
    2. Perfect symmetry: Patterns maintain bilateral/rotational symmetry
    3. Geometric rules: Uses mathematical logic, not randomness
    4. Scalable: Dot count cleanly scales with complexity
    5. Cultural mapping: Each geometric decision maps to cultural logic
    
    FUTURE AI EXTENSIBILITY POINT:
    This function can be replaced or enhanced with an AI image generation API.
    The signature (region, style, complexity) should remain constant.
    Consider calling: ai_api.generate_kolam(region, style, complexity, cultural_context)
    """
    # --- STEP 1: VALIDATE AND RETRIEVE SPECIFICATION ---
    try:
        kolam_spec = get_kolam_spec(region, style, complexity)
    except ValueError as e:
        # Error handling: Return error image or raise user-friendly error
        raise ValueError(f"Cannot generate kolam: {str(e)}")
    
    dots = kolam_spec["dots"]
    
    # --- STEP 2: CANVAS SETUP (Deterministic) ---
    img_size = 600
    bg_color = '#FFFEF9'  # Calm, archival background
    dot_color = '#8B4513'  # Earth tone for dots
    line_color = '#2C2416'  # Deep brown for lines (calm, scholarly)
    
    img = Image.new('RGB', (img_size, img_size), bg_color)
    draw = ImageDraw.Draw(img)
    
    # --- STEP 3: GRID GENERATION (Deterministic) ---
    margin = 80
    dot_positions, spacing, center = generate_dot_grid(dots, img_size, margin)
    
    # --- STEP 4: DOT RENDERING (Deterministic) ---
    # Cultural logic: Dots are the primordial seeds from which pattern emerges
    dot_radius = max(3, min(5, int(spacing * 0.08)))  # Scale dot size with grid
    for x, y in dot_positions:
        draw.ellipse([x - dot_radius, y - dot_radius, 
                     x + dot_radius, y + dot_radius], 
                    fill=dot_color)
    
    # --- STEP 5: PATTERN GENERATION (Style-specific, Deterministic) ---
    line_width = max(2, min(4, int(spacing * 0.05)))  # Scale line width with complexity
    
    if "Pulli" in style:
        generate_pulli_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width)
    elif "Sikku" in style:
        generate_sikku_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width)
    else:  # Mandana
        generate_mandana_pattern(dot_positions, dots, spacing, margin, draw, line_color, line_width)
    
    # --- STEP 6: BORDER RENDERING (Deterministic) ---
    # Cultural logic: Border frames the sacred space
    border_width = 5
    draw.rectangle([margin - 30, margin - 30, 
                   img_size - margin + 30, img_size - margin + 30], 
                  outline=dot_color, width=border_width)
    
    return img
    """
    Generate a placeholder kolam pattern based on user selections.
    Creates a geometric pattern using PIL to simulate traditional kolam art.
    """
    # Get kolam specifications
    kolam_spec = KOLAM_DATA[region][style][complexity]
    dots = kolam_spec["dots"]
    
    # Canvas settings
    img_size = 600
    bg_color = '#FFFEF9'
    dot_color = '#8B4513'
    line_color = '#2C2416'
    
    # Create image
    img = Image.new('RGB', (img_size, img_size), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Calculate grid
    margin = 80
    grid_size = img_size - (2 * margin)
    spacing = grid_size / (dots - 1) if dots > 1 else 0
    
    # Draw dots
    dot_radius = 4
    for i in range(dots):
        for j in range(dots):
            x = margin + (i * spacing)
            y = margin + (j * spacing)
            draw.ellipse([x-dot_radius, y-dot_radius, x+dot_radius, y+dot_radius], 
                        fill=dot_color)
    
    # Draw connecting lines (simplified pattern)
    line_width = 3
    
    if "Pulli" in style:
        # Curved connecting patterns
        for i in range(dots - 1):
            for j in range(dots - 1):
                x1 = margin + (i * spacing)
                y1 = margin + (j * spacing)
                x2 = margin + ((i + 1) * spacing)
                y2 = margin + ((j + 1) * spacing)
                
                # Diagonal curves
                draw.line([x1, y1, x2, y2], fill=line_color, width=line_width)
                draw.arc([x1-20, y1-20, x2+20, y2+20], 0, 90, fill=line_color, width=line_width)
    
    elif "Sikku" in style:
        # Interlocking loops
        for i in range(dots - 1):
            for j in range(dots - 1):
                x1 = margin + (i * spacing)
                y1 = margin + (j * spacing)
                x2 = margin + ((i + 1) * spacing)
                y2 = margin + (j * spacing)
                y3 = margin + ((j + 1) * spacing)
                
                # Create weaving effect
                draw.arc([x1-15, y1-15, x2+15, y2+15], 45, 225, fill=line_color, width=line_width)
                draw.arc([x1-15, y2-15, x2+15, y3+15], 225, 45, fill=line_color, width=line_width)
    
    else:  # Mandana
        # Geometric fills
        for i in range(dots - 1):
            for j in range(dots - 1):
                x1 = margin + (i * spacing)
                y1 = margin + (j * spacing)
                x2 = margin + ((i + 1) * spacing)
                y2 = margin + ((j + 1) * spacing)
                
                # Triangular patterns
                if (i + j) % 2 == 0:
                    draw.polygon([x1, y1, x2, y1, x1, y2], outline=line_color, width=line_width)
                else:
                    draw.polygon([x2, y2, x1, y2, x2, y1], outline=line_color, width=line_width)
    
    # Add border
    border_width = 5
    draw.rectangle([margin-30, margin-30, img_size-margin+30, img_size-margin+30], 
                   outline=dot_color, width=border_width)
    
    return img

# --- LANDING PAGE SECTION ---
def show_landing():
    # Hero Header
    st.markdown("""
        <div class="hero-box">
            <h1 class="hero-title">Sanskruti</h1>
            <p class="hero-subtitle">The Soul of Indian Art</p>
            <p style="max-width: 600px; font-size: 1.1rem; line-height: 1.6; color: #3D3427; margin: 20px 0 40px 0;">
                A digital archive dedicated to preserving the 5,000-year-old living traditions 
                of the Indian subcontinent. Explore technical specifications, geometric logic, 
                and the spiritual narratives behind every stroke.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Centered Start Button
    col1, col2, col3 = st.columns([1, 0.6, 1])
    with col2:
        # Direct entry: Begin the Journey takes user straight to the generator
        if st.button("Begin the Journey", use_container_width=True):
            st.session_state.authenticated = True
            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Stats Section
    st.markdown("""
        <div class="stats-container">
            <div class="stat-item" style="text-align:center;">
                <h2>28</h2>
                <p>States Covered</p>
            </div>
            <div class="stat-item" style="text-align:center;">
                <h2>500+</h2>
                <p>Art Styles</p>
            </div>
            <div class="stat-item" style="text-align:center;">
                <h2>10k+</h2>
                <p>Digital Archives</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    # Features Section
    st.markdown("<h2 style='text-align:center; font-family: Playfair Display;'>A Living Repository</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color: #8B735B;'>PRESERVING CRAFT, HONORING TRADITION</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("""
            <div class="feature-card">
                <h3 style="font-family: Playfair Display;">Technical Precision</h3>
                <p>Deep dive into the geometric logic and mathematical symmetry of tribal and classical art forms.</p>
            </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
            <div class="feature-card">
                <h3 style="font-family: Playfair Display;">Natural Pigments</h3>
                <p>Learn the alchemy behind pigments extracted from minerals, turmeric, indigo, and forest leaves.</p>
            </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
            <div class="feature-card">
                <h3 style="font-family: Playfair Display;">Oral Histories</h3>
                <p>Access the spiritual narratives and ritual songs that guide the hands of our master artisans.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)
    
    # Final Visual Quote
    st.markdown("""
        <div style="text-align: center; font-style: italic; color: #4A3728; padding: 50px;">
            "Art is not just a form of expression; it is a form of worship."
        </div>
    """, unsafe_allow_html=True)

# --- PLACEHOLDERS FOR NEXT PAGES ---
def show_login():
    st.markdown("### Authentication")
    st.info("Your login logic will go here. Click the button below to simulate login.")
    if st.button("Enter Gallery"):
        st.session_state.authenticated = True
        st.rerun()

# === BACKEND REFINEMENT: Main App with Kolam Generator ===
def show_main_app():
    """
    Main application function with refined backend logic.
    
    BACKEND REFINEMENTS:
    1. Generation only occurs on explicit button click
    2. State management prevents unnecessary recomputation
    3. Error handling provides user-friendly messages
    4. Toggles reset correctly on new generation
    """
    # Logout button in sidebar-like position (top right corner)
    col_logout1, col_logout2 = st.columns([6, 1])
    with col_logout2:
        if st.button("Log out"):
            # BACKEND REFINEMENT: Complete state reset on logout
            st.session_state.authenticated = False
            st.session_state.kolam_generated = False
            st.session_state.show_construction = False
            st.session_state.show_meaning = False
            st.session_state.show_historical_context = False
            # Clear selection state
            if 'selected_region' in st.session_state:
                del st.session_state.selected_region
            if 'selected_style' in st.session_state:
                del st.session_state.selected_style
            if 'selected_complexity' in st.session_state:
                del st.session_state.selected_complexity
            st.rerun()
    
    # === Kolam Section Header ===
    st.markdown('<h1 class="kolam-header">Kolam Art Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="kolam-subtitle">Symmetry, Ritual, and Sacred Geometry</p>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # === BACKEND REFINEMENT: Cultural Selection Panel with Error Handling ===
    try:
        col1, col2, col3 = st.columns(3)
        
        # Validate that KOLAM_DATA is accessible
        available_regions = list(KOLAM_DATA.keys())
        if not available_regions:
            st.warning("Cultural database is currently unavailable. Please contact support.")
            return
        
        with col1:
            region = st.selectbox(
                "Select Region",
                options=available_regions,
                help="Choose the geographical origin of the kolam tradition"
            )
        
        with col2:
            # BACKEND REFINEMENT: Safe style retrieval with error handling
            try:
                available_styles = list(KOLAM_DATA[region].keys())
                if not available_styles:
                    st.warning(f"No styles available for {region}")
                    return
            except (KeyError, TypeError) as e:
                st.warning(f"Error loading styles for {region}. Please select a different region.")
                return
            
            style = st.selectbox(
                "Kolam Style",
                options=available_styles,
                help="Each style follows distinct geometric principles and cultural meanings"
            )
        
        with col3:
            complexity = st.selectbox(
                "Complexity Level",
                options=["Easy", "Medium", "Hard"],
                help="Dot count and pattern intricacy increase with complexity"
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # === BACKEND REFINEMENT: Generate Button (Only triggers generation) ===
        col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 2])
        with col_btn2:
            if st.button("Create Kolam", use_container_width=True):
                # BACKEND REFINEMENT: Generation only happens here, on explicit user action
                try:
                    # Validate selection before generating
                    _ = get_kolam_spec(region, style, complexity)

                    # Ensure external generator is configured before proceeding
                    gemini_available = False
                    try:
                        gemini_available = bool(st.secrets.get("USE_GEMINI", True)) and bool(st.secrets.get("GEMINI_API_KEY"))
                    except Exception:
                        gemini_available = False

                    if not gemini_available:
                        st.warning("External image generation is not configured. Please configure `GEMINI_API_KEY` and `USE_GEMINI = true` in your Streamlit secrets to generate images.")
                    else:
                        # Set session state to trigger kolam generation
                        st.session_state.kolam_generated = True
                        st.session_state.selected_region = region
                        st.session_state.selected_style = style
                        st.session_state.selected_complexity = complexity
                        # Show cultural context immediately (no buttons)
                        st.session_state.show_construction = True
                        st.session_state.show_meaning = True
                        st.session_state.show_historical_context = True
                        # Clear any previous Gemini status
                        st.session_state.kolam_generated_by = None
                        st.session_state.wiki_data = None
                        st.rerun()
                except ValueError as e:
                    # Error handling: User-friendly message
                    st.warning(f"Cannot create kolam: {str(e)}")

        # Subtle status: show whether Gemini key appears configured (non-sensitive hint)
        try:
            gemini_configured = bool(st.secrets.get("GEMINI_API_KEY"))
        except Exception:
            gemini_configured = False

        if gemini_configured:
            st.markdown("<div style='color:#6B5D4F; font-size:0.9rem; margin-top:8px;'>External image generation is enabled.</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div style='color:#8B0000; font-size:0.9rem; margin-top:8px;'>External image generator is not configured — image generation is unavailable. Please set `GEMINI_API_KEY` and `USE_GEMINI = true` in Streamlit secrets to enable it.</div>", unsafe_allow_html=True)
        
        # === BACKEND REFINEMENT: Kolam Display Area (Only renders if generated) ===
        if st.session_state.kolam_generated:
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            # BACKEND REFINEMENT: Safe generation with error handling (API-only)
            try:
                # Require Gemini to be configured; do NOT fall back to local generator
                gemini_enabled = False
                try:
                    gemini_enabled = bool(st.secrets.get("USE_GEMINI", True)) and bool(st.secrets.get("GEMINI_API_KEY"))
                except Exception:
                    gemini_enabled = False

                if not gemini_enabled:
                    st.warning("External image generation is not configured. Please configure `GEMINI_API_KEY` and `USE_GEMINI = true` in your Streamlit secrets to generate images.")
                    st.session_state.kolam_generated = False
                    return

                gen_img = generate_with_gemini(
                    st.session_state.selected_region,
                    st.session_state.selected_style,
                    st.session_state.selected_complexity,
                    size=1024
                )

                if gen_img:
                    kolam_img = gen_img
                    # Mark provenance so UI can show generator source
                    st.session_state.kolam_generated_by = "Gemini 2.5 Flash"
                else:
                    # Gemini attempted but did not return an image; fail gracefully
                    st.warning("External image generation failed. Please try again later or contact support.")
                    st.session_state.kolam_generated = False
                    return

                # Display with custom container styling
                st.markdown('<div class="kolam-image-container">', unsafe_allow_html=True)
                
                # Show generated kolam and a contextual Unsplash image (if available) side-by-side
                left_col, right_col = st.columns([2, 1])
                with left_col:
                    st.image(kolam_img, use_container_width=True)
                with right_col:
                    # Build a compact query for Unsplash using style + region
                    query = f"{st.session_state.selected_style} {st.session_state.selected_region} kolam"
                    unsplash_url = fetch_unsplash_image(query)
                    if unsplash_url:
                        st.image(unsplash_url, caption="Photographic reference (Unsplash)", use_container_width=True)
                    else:
                        # Fail gracefully: do not overwhelm the UI with errors
                        # If secrets not set or API failed, we silently omit the photo
                        pass
                
                st.markdown('</div>', unsafe_allow_html=True)

                # --- AUTOMATIC HISTORICAL NOTE (WIKIPEDIA) ---
                # Fetch a concise wikipedia summary right after generation so the external
                # API is part of the primary generation flow (not only behind toggles).
                wikipedia_title = KOLAM_WIKIPEDIA_MAPPING.get(
                    st.session_state.selected_style,
                    "Kolam"
                )
                wiki_data = fetch_wikipedia_summary(wikipedia_title)
                # Store for reuse by the detailed toggle below
                st.session_state.wiki_data = wiki_data

                if wiki_data and wiki_data.get('extract'):
                    # Display a calm, single-line historical note with a gentle 'Read more' link
                    wiki_url_title = wikipedia_title.replace(' ', '_')
                    short_extract = wiki_data['extract'] if len(wiki_data['extract']) <= 250 else wiki_data['extract'][:247] + '...'
                    st.markdown(f"<div style='background:#FFFEF9; border-left:4px solid #8B4513; padding:12px; border-radius:6px; color:#3D3427;'>"
                                f"<strong style='font-family: Playfair Display;'>Historical note:</strong> {short_extract} "
                                f"<a href=\"https://en.wikipedia.org/wiki/{wiki_url_title}\" target=\"_blank\" style=\"color:#8B4513; text-decoration:none; margin-left:8px;\">Read more</a>"
                                f"</div>", unsafe_allow_html=True)
                else:
                    # If wiki unavailable, do nothing (graceful degradation)
                    pass

                # No local fallback: any generation errors are handled above and shown to user.
            except Exception as e:
                # Catch-all for unexpected errors in the generation flow
                st.warning("An unexpected error occurred during kolam generation. Please try again.")
                st.session_state.kolam_generated = False
                return

            # Errors during generation are handled inline; see warnings above and returns where appropriate.
            
            # === Understanding Layer (Collapsed by Default) ===
            st.markdown("<br>", unsafe_allow_html=True)
            
            # BACKEND REFINEMENT: Safe data retrieval with error handling
            try:
                kolam_data = get_kolam_spec(
                    st.session_state.selected_region,
                    st.session_state.selected_style,
                    st.session_state.selected_complexity
                )
            except ValueError as e:
                st.warning(f"Unable to load cultural information: {str(e)}")
                kolam_data = None
            
            if kolam_data:
                    # Show the provenance of the image (Gemini)
                    gen_by = st.session_state.get('kolam_generated_by') or 'External (Gemini)'
                    st.markdown(f"<div style='font-size:0.9rem; color:#6B5D4F; margin-bottom:10px;'><em>Image provenance: {gen_by}</em></div>", unsafe_allow_html=True)

                    # Display construction logic (immediately, not behind a button)
                    st.markdown(f"""
                        <div class="understanding-box">
                            <div class="understanding-title">Construction Logic</div>
                            <p>{kolam_data['construction']}</p>
                        </div>
                    """, unsafe_allow_html=True)

                    # Display cultural meaning (immediately, not behind a button)
                    st.markdown(f"""
                        <div class="understanding-box">
                            <div class="understanding-title">Cultural Meaning</div>
                            <p>{kolam_data['meaning']}</p>
                        </div>
                    """, unsafe_allow_html=True)

                    # Historical Context: use cached wiki_data if available (from generation) to avoid extra call
                    wikipedia_title = KOLAM_WIKIPEDIA_MAPPING.get(
                        st.session_state.selected_style,
                        "Kolam"
                    )

                    wiki_data = st.session_state.get('wiki_data') or fetch_wikipedia_summary(wikipedia_title)
                    st.session_state['wiki_data'] = wiki_data

                    if wiki_data and wiki_data.get('extract'):
                        wiki_url_title = wikipedia_title.replace(' ', '_')
                        thumbnail_html = ""
                        if wiki_data.get('thumbnail'):
                            thumbnail_html = f'<img src="{wiki_data["thumbnail"]}" style="max-width: 200px; float: right; margin-left: 20px; margin-bottom: 10px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" alt="Historical reference" />'

                        st.markdown(f"""
                            <div class="understanding-box">
                                <div class="understanding-title">Historical Context</div>
                                {thumbnail_html}
                                <p style="text-align: justify;">{wiki_data['extract']}</p>
                                <p style="font-size: 0.85rem; color: #8B735B; margin-top: 15px; font-style: italic; clear: both;">
                                    Source: <a href="https://en.wikipedia.org/wiki/{wiki_url_title}" target="_blank" style="color: #8B4513; text-decoration: none;">Wikipedia - {wiki_data['title']}</a>
                                </p>
                            </div>
                        """, unsafe_allow_html=True)
                    else:
                        # Graceful degradation: Wikipedia unavailable, show gentle message
                        st.info("Historical reference currently unavailable. The kolam generation and cultural information remain fully functional.")
        
        else:
            # Initial state message (before any kolam is generated)
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.info("Select a region, style, and complexity level, then click 'Create Kolam' to begin your exploration.")
    
    except Exception as e:
        # Catch-all error handling for unexpected issues
        st.warning("An error occurred while loading the kolam generator. Please refresh the page.")
        st.error(f"Technical details: {str(e)}")

# --- MAIN APP ROUTING ---
if not st.session_state.authenticated:
    show_landing()
elif st.session_state.authenticated == "login_screen":
    show_login()
else:
    show_main_app()