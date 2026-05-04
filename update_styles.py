import re

with open('index.html', 'r') as f:
    content = f.read()

# 1. Replace variables
old_vars = """        :root {
            /* Brand Colors */
            --saffron: #E8821A;
            --crimson: #8B1A1A;
            --cream: #FBF6EE;
            --gold: #C8922A;
            --dark-green: #2C4A2E;
            --text-color: #2D2D2D;
        }"""
new_vars = """        :root {
            /* Brand Colors */
            --saffron: #C4702A;
            --saffron-light: #D4904A;
            --crimson: #6B1A1A;
            --cream: #F5ECD7;
            --cream-dark: #E8D5B0;
            --gold: #A67C3A;
            --dark-green: #1E3A26;
            --text-dark: #1C0F07;
            --text-mid: #3D2010;
        }"""
content = content.replace(old_vars, new_vars)

# 2. Add noise to body
old_body = """        body {
            font-family: 'EB Garamond', serif;
            background-color: var(--cream);
            color: var(--text-color);
            line-height: 1.6;
            font-size: 18px;
            overflow-x: hidden;
        }"""
new_body = """        body {
            font-family: 'EB Garamond', serif;
            background-color: var(--cream);
            color: var(--text-mid);
            line-height: 1.6;
            font-size: 18px;
            overflow-x: hidden;
            position: relative;
        }

        body::before {
            content: '';
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            pointer-events: none;
            z-index: 9999;
            opacity: 0.4;
            background-image: url('data:image/svg+xml;utf8,%3Csvg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"%3E%3Cfilter id="noiseFilter"%3E%3CfeTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/%3E%3C/filter%3E%3Crect width="100%25" height="100%25" filter="url(%23noiseFilter)"/%3E%3C/svg%3E');
        }"""
content = content.replace(old_body, new_body)

# 3. text-color to text-mid
content = content.replace('var(--text-color)', 'var(--text-mid)')

# 4. border-radius to 2px for elements
content = re.sub(r'border-radius: 50px;', r'border-radius: 2px;', content)
content = re.sub(r'border-radius: 20px;', r'border-radius: 2px;', content)
content = re.sub(r'border-radius: 10px;', r'border-radius: 2px;', content)
content = re.sub(r'border-radius: 15px;', r'border-radius: 2px;', content)
content = re.sub(r'border-radius: 8px;', r'border-radius: 2px;', content)

# 5. Fix up border colors to use cream-dark
content = re.sub(r'border: 12px solid var\(--cream\);', r'border: 12px solid var(--cream-dark);', content)
content = re.sub(r'border: 1px solid rgba\(200, 146, 42, 0.15\);', r'border: 1px solid var(--cream-dark);', content)
content = re.sub(r'border: 1px solid rgba\(200, 146, 42, 0.2\);', r'border: 1px solid var(--cream-dark);', content)
content = re.sub(r'border: 1px solid rgba\(200, 146, 42, 0.4\);', r'border: 1px solid var(--cream-dark);', content)
content = re.sub(r'border: 2px dashed rgba\(251, 246, 238, 0.4\);', r'border: 2px dashed rgba(232, 213, 176, 0.4);', content) # roughly cream-dark

# Fix menu-section bg to use the new saffron color instead of the old rgba
content = content.replace('rgba(232, 130, 26, 0.04)', 'rgba(196, 112, 42, 0.04)') # based on C4702A
content = content.replace('rgba(232, 130, 26, 0.08)', 'rgba(196, 112, 42, 0.08)')
content = content.replace('rgba(251, 246, 238', 'rgba(245, 236, 215') # cream

with open('index.html', 'w') as f:
    f.write(content)
