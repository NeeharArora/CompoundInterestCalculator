# Web Version - Compound Interest Calculator

A modern, interactive web-based compound interest calculator built with vanilla HTML, CSS, and JavaScript.

## 📋 Features

- **Real-time Calculations:** Instantly see how your investment grows
- **Preset Benchmarks:** Quick calculations for common scenarios (3%, 5%, 7%, 10% annual returns)
- **Flexible Inputs:** Customize principal, years, and interest rate
- **Responsive Design:** Works perfectly on desktop, tablet, and mobile
- **Dark Theme:** Easy on the eyes with a professional dark UI

## 🚀 How to Use

### Option 1: Direct Browser
Simply open `index.html` in your web browser:
```bash
# Windows
start index.html

# macOS
open index.html

# Linux
xdg-open index.html
```

### Option 2: Local Server (Recommended)
```bash
# Using Python 3
python -m http.server 8000

# Using Node.js
npx http-server

# Then open: http://localhost:8000
```

## 🔧 Technical Details

### Files
- `index.html` - HTML structure and inline CSS/JavaScript
- All styling and functionality is self-contained in one file

### Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Any modern browser with ES6 support

## 📊 Calculator Inputs

| Input | Range | Default |
|-------|-------|---------|
| Principal | $0 - unlimited | $1,000 |
| Annual Return | 0% - 100% | 5% |
| Years | 1 - 100 | 10 |

## 🎨 UI Components

- **Header:** Logo, title, and live badge
- **Ticker Strip:** Animated benchmark display
- **Benchmark Cards:** Quick-select return rates
- **Input Form:** Principal, return rate, time period
- **Results Display:** Final amount and growth visualization
- **Responsive Grid Layout:** Adapts to all screen sizes

## 💡 Future Enhancements

- [ ] Export results to CSV/PDF
- [ ] Multiple investment scenarios
- [ ] Historical data comparison
- [ ] Advanced options (inflation, taxes, monthly contributions)
- [ ] Data visualization charts

## 👨‍💻 Development

To modify the calculator:

1. Open `index.html` in your code editor
2. The CSS is in the `<style>` tag (lines 8-100+)
3. The JavaScript is in the `<script>` tag (bottom of file)
4. Test in your browser as you make changes

## 📝 Notes

- All calculations are performed client-side (no server needed)
- Data is not stored or transmitted anywhere
- Fully self-contained and portable

---

**Version:** 1.0
**Last Updated:** April 2026
