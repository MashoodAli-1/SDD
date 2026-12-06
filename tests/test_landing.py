import re

import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def get_page(client):
    response = client.get('/')
    assert response.status_code == 200
    return response.get_data(as_text=True)


def get_hero(client):
    page = get_page(client)
    match = re.search(r'<section class="hero".*?</section>', page, re.S)
    assert match, 'hero section not found'
    return match.group(0)


def test_hero_copy(client):
    """REQ-001: the hero carries the new copy."""
    hero = get_hero(client)
    assert 'Free to use · No credit card needed' in hero
    assert 'Track every rupee.' in hero
    assert 'Know where it goes.' in hero
    assert (
        'Spendly helps you log expenses, spot patterns, and stay on budget'
        ' — without the spreadsheet headache.'
    ) in ' '.join(hero.split())
    assert 'Create free account' in hero
    assert 'See how it works' in hero


def test_hero_old_copy_removed(client):
    """REQ-001: the old hero copy and the hero Sign in button are gone."""
    hero = get_hero(client)
    assert 'Personal Finance Tracker' not in hero
    assert 'Know where your' not in hero
    assert 'Start tracking free' not in hero
    assert 'Sign in' not in hero


def test_hero_structure(client):
    """REQ-002: the second title line is a styled accent span, not italic."""
    hero = get_hero(client)
    assert re.search(
        r'<span class="hero-title-accent">\s*Know where it goes\.\s*</span>', hero
    )
    assert '<em' not in hero


def test_hero_button_links(client):
    """REQ-005: the hero buttons go to /register and #features."""
    hero = get_hero(client)
    assert re.search(r'<a href="/register"[^>]*>\s*Create free account\s*</a>', hero)
    assert re.search(r'<a href="#features"[^>]*>\s*See how it works\s*</a>', hero)


def test_features_anchor(client):
    """REQ-005: the features section carries the id the hero links to."""
    page = get_page(client)
    assert re.search(r'<section[^>]*class="features"[^>]*id="features"|'
                     r'<section[^>]*id="features"[^>]*class="features"', page)


def test_other_sections_unchanged(client):
    """REQ-006: features cards and the CTA section keep their content."""
    page = get_page(client)
    assert 'Log expenses instantly' in page
    assert 'Understand your patterns' in page
    assert 'Filter by time period' in page
    assert 'Ready to take control?' in page
    assert 'Join thousands of people who track their expenses with Spendly.' in page


def test_dashboard_stats(client):
    """REQ-003: the dashboard shows the three stat cards with static values."""
    hero = get_hero(client)
    for text in (
        'This month', '₹18,240', '+12% vs last',
        'Budget left', '₹6,760', '43% remaining',
        'Transactions', '34', 'this month',
    ):
        assert text in hero, text
    assert 'dash-stat-note--down' in hero
    assert 'dash-stat-note--good' in hero


def test_dashboard_categories(client):
    """REQ-003: Food, Travel, Bills bars in order, with no per-category amounts."""
    hero = get_hero(client)
    food, travel, bills = (hero.index(name) for name in ('Food', 'Travel', 'Bills'))
    assert food < travel < bills
    for old_amount in ('₹4,500', '₹3,200', '₹2,050', '₹1,800', '₹12,450'):
        assert old_amount not in hero
    for name in ('Health', 'Transport', 'March 2026'):
        assert name not in hero


def test_hero_has_no_images_or_scripts(client):
    """NFR-001: the hero adds no images, scripts or external requests."""
    hero = get_hero(client)
    assert '<img' not in hero
    assert '<script' not in hero
    assert 'http://' not in hero and 'https://' not in hero


def test_dashboard_not_hidden_in_css():
    """REQ-004: no stylesheet rule hides the hero dashboard on small screens."""
    with open('static/css/style.css', encoding='utf-8') as css_file:
        css = css_file.read()
    for selector in ('hero-visual', 'dash'):
        for block in re.findall(r'\.%s[^{]*\{([^}]*)\}' % selector, css):
            assert 'display: none' not in block and 'display:none' not in block
