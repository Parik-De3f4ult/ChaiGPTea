from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ChaiGPTea - Your Perfect Comfort, Calculated</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #2c1810;
            overflow-x: hidden;
        }
        
        .hero {
            background: linear-gradient(135deg, #8B4513 0%, #D2691E 50%, #CD853F 100%);
            color: white;
            padding: 100px 20px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        
        .hero::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><text y="50" font-size="60" opacity="0.1">☕</text></svg>');
            background-size: 100px;
            opacity: 0.3;
        }
        
        .hero-content {
            position: relative;
            z-index: 1;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        h1 {
            font-size: 3.5em;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            animation: fadeInDown 1s ease-out;
        }
        
        .tagline {
            font-size: 1.5em;
            margin-bottom: 40px;
            opacity: 0.95;
            animation: fadeInUp 1s ease-out 0.3s both;
        }
        
        .cta-button {
            background: white;
            color: #8B4513;
            padding: 18px 45px;
            font-size: 1.2em;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            animation: fadeInUp 1s ease-out 0.6s both;
        }
        
        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        }
        
        .problem-solution {
            display: grid;
            grid-template-columns: 1fr 1fr;
            max-width: 1200px;
            margin: 80px auto;
            padding: 0 20px;
            gap: 60px;
        }
        
        .section-card {
            background: #f8f5f0;
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        
        .section-card:hover {
            transform: translateY(-5px);
        }
        
        .section-card h2 {
            color: #8B4513;
            font-size: 2.2em;
            margin-bottom: 20px;
        }
        
        .section-card.problem h2 {
            color: #dc3545;
        }
        
        .section-card.solution h2 {
            color: #28a745;
        }
        
        .gpt-system {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: white;
            padding: 80px 20px;
            text-align: center;
        }
        
        .gpt-system h2 {
            font-size: 2.8em;
            margin-bottom: 50px;
            color: #FFD700;
        }
        
        .gpt-features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 40px;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .feature-card {
            background: rgba(255,255,255,0.1);
            padding: 40px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
            transition: all 0.3s ease;
        }
        
        .feature-card:hover {
            background: rgba(255,255,255,0.15);
            transform: scale(1.05);
        }
        
        .feature-icon {
            font-size: 3em;
            margin-bottom: 20px;
        }
        
        .feature-card h3 {
            color: #FFD700;
            font-size: 1.5em;
            margin-bottom: 15px;
        }
        
        .key-pitch {
            background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
            padding: 80px 20px;
            text-align: center;
        }
        
        .key-pitch h2 {
            font-size: 2.5em;
            color: #2c1810;
            margin-bottom: 30px;
        }
        
        .pitch-quote {
            font-size: 1.8em;
            font-style: italic;
            max-width: 900px;
            margin: 0 auto;
            color: #2c1810;
            line-height: 1.6;
        }
        
        .market-section {
            max-width: 1200px;
            margin: 80px auto;
            padding: 0 20px;
            text-align: center;
        }
        
        .market-section h2 {
            color: #8B4513;
            font-size: 2.5em;
            margin-bottom: 40px;
        }
        
        .market-stats {
            display: flex;
            justify-content: space-around;
            flex-wrap: wrap;
            gap: 40px;
            margin-top: 50px;
        }
        
        .stat-card {
            background: linear-gradient(135deg, #8B4513 0%, #D2691E 100%);
            color: white;
            padding: 40px;
            border-radius: 15px;
            min-width: 250px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .stat-number {
            font-size: 3em;
            font-weight: bold;
            margin-bottom: 10px;
        }
        
        .footer {
            background: #2c1810;
            color: white;
            text-align: center;
            padding: 60px 20px;
        }
        
        .footer h2 {
            font-size: 2.5em;
            margin-bottom: 30px;
        }
        
        .footer p {
            font-size: 1.3em;
            margin-bottom: 40px;
            opacity: 0.9;
        }
        
        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @media (max-width: 768px) {
            h1 {
                font-size: 2.5em;
            }
            
            .problem-solution {
                grid-template-columns: 1fr;
                gap: 30px;
            }
            
            .section-card {
                padding: 30px;
            }
            
            .gpt-features {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="hero">
        <div class="hero-content">
            <h1>ChaiGPTea ☕</h1>
            <p class="tagline">Your Perfect Comfort, Calculated</p>
            <button class="cta-button">Experience Perfection</button>
        </div>
    </div>
    
    <div class="problem-solution">
        <div class="section-card problem">
            <h2>The Problem</h2>
            <p>Good chai is notoriously inconsistent. It depends on the mood of the person mixing the spices, the quality of the tea leaves, and the region.</p>
            <p style="margin-top: 20px;">Customers are often left with a bland, weak, or overly sweet imitation of what chai should be.</p>
        </div>
        
        <div class="section-card solution">
            <h2>Our Solution</h2>
            <p>ChaiGPTea uses its proprietary "GPT" system (Generative Precision Technology) to analyze spice quality, historical recipe data, and real-time customer feedback.</p>
            <p style="margin-top: 20px;">This ensures that every batch of our Chai Masala Blend is perfectly balanced—traditional flavor, scientifically perfected.</p>
        </div>
    </div>
    
    <div class="gpt-system">
        <h2>How Our GPT System Works</h2>
        <div class="gpt-features">
            <div class="feature-card">
                <div class="feature-icon">📚</div>
                <h3>Historical Flavor Data</h3>
                <p>Thousands of classic, regional chai recipes from India, mapping flavor profiles and precise spice ratios.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🌿</div>
                <h3>Ingredient Quality Analysis</h3>
                <p>Real-time data on the potency and oil content of our ethically sourced spices. If one spice is weaker, our system compensates the ratio.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">⭐</div>
                <h3>Customer Feedback Loop</h3>
                <p>Real-time reviews and flavor intensity ratings dynamically adjust our Chai Masala Blend before every production run.</p>
            </div>
        </div>
    </div>
    
    <div class="key-pitch">
        <h2>Our Key Difference</h2>
        <p class="pitch-quote">"We're not just selling tea; we're selling consistent, personalized perfection. The flavor profile of our ChaiGPTea is the result of thousands of data points, not guesswork."</p>
    </div>
    
    <div class="market-section">
        <h2>The Market Opportunity</h2>
        <p style="font-size: 1.3em; line-height: 1.8;">We're positioning ourselves in the billion-dollar specialty tea market as a premium product for the modern, mindful consumer who demands quality and consistency.</p>
        
        <div class="market-stats">
            <div class="stat-card">
                <div class="stat-number">100%</div>
                <div>Consistent Quality</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-number">1000s</div>
                <div>Data Points Per Batch</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-number">∞</div>
                <div>Perfect Cups</div>
            </div>
        </div>
    </div>
    
    <div class="footer">
        <h2>Join the Chai Revolution</h2>
        <p>Be part of bringing the world's most consistent, comforting, and scientifically perfected chai to the market.</p>
        <button class="cta-button">Get Started Today</button>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
