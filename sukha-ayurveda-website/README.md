# Sukha Ayurveda Premium Website

A premium, modern website for Sukha Ayurveda - Ayurvedic and energetic body treatments in the heart of the Illiez valley.

## Features

- **Modern, Responsive Design**: Beautiful, mobile-friendly layout that works on all devices
- **Premium UI/UX**: Clean, professional design with smooth animations and transitions
- **Full Navigation**: Easy-to-use navigation with mobile menu support
- **Service Sections**:
  - Ayurvedic Care
  - Motherhood Support (Pregnancy/Postpartum)
  - Sonosensory Treatments
  - Sports & Recovery
- **Conditions Addressed**: Energy balancing, stress, sleep disorders, pain management, and more
- **Contact Form**: Easy way for clients to get in touch
- **ASCA Accreditation Highlighted**: Professional credentials displayed throughout

## Technology Stack

- **Framework**: Next.js 14 (React)
- **Language**: TypeScript
- **Styling**: CSS Modules
- **Features**: Server-side rendering, optimized performance

## Getting Started

### Prerequisites

- Node.js 18+ installed
- npm or yarn package manager

### Installation

1. Navigate to the project directory:
```bash
cd sukha-ayurveda-website
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

4. Open your browser and visit:
```
http://localhost:3000
```

### Build for Production

To create an optimized production build:

```bash
npm run build
npm start
```

## Project Structure

```
sukha-ayurveda-website/
├── app/
│   ├── globals.css         # Global styles and CSS variables
│   ├── layout.tsx          # Root layout with metadata
│   ├── page.tsx            # Home page component
│   └── page.module.css     # Home page styles
├── components/
│   ├── Navigation.tsx      # Navigation component
│   └── Navigation.module.css
├── public/
│   └── images/             # Image assets (add your images here)
├── package.json
├── tsconfig.json
└── next.config.js
```

## Customization

### Adding Images

1. Place your images in `public/images/`
2. Update the image placeholders in `app/page.tsx`:

```tsx
// Replace:
<div className={styles.imagePlaceholder}>
  <p>Image description</p>
</div>

// With:
<img src="/images/your-image.jpg" alt="Description" />
```

### Color Scheme

The color scheme is defined in `app/globals.css` using CSS variables:

```css
:root {
  --primary-color: #2c5f2d;      /* Main green */
  --secondary-color: #97bc62;    /* Light green */
  --accent-color: #c9a961;       /* Gold accent */
  --text-dark: #2d2d2d;
  --text-light: #666;
  --bg-light: #faf9f7;
  --white: #ffffff;
}
```

### Contact Information

Update contact details in `app/page.tsx` in the Contact Section (around line 180).

### Adding New Pages

Create new pages in the `app/` directory:

```bash
app/
├── about/
│   └── page.tsx
├── services/
│   └── page.tsx
└── pricing/
    └── page.tsx
```

## Sections Included

1. **Hero Section**: Eye-catching introduction with call-to-action buttons
2. **Introduction**: Overview of services and ASCA accreditation
3. **Services Grid**: Four main service categories with links
4. **Sonosensory Section**: Detailed information about sound therapy
5. **Conditions Treated**: Grid of all conditions addressed
6. **Contact Section**: Contact information and form
7. **Footer**: Site links and information

## Navigation Menu

- RECEPTION
- AYURVEDA
- SONOSENSORY
- PRICES & PRACTICAL INFORMATION
- CONTACT
- ABOUT US

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## Performance

- Server-side rendering for fast initial load
- Optimized images and assets
- Minimal JavaScript for better performance
- Mobile-first responsive design

## Next Steps

1. Add real images to `public/images/`
2. Update contact information (phone, email, address)
3. Connect contact form to backend or email service
4. Add prices page content
5. Create about us page
6. Add logo images
7. Set up analytics (Google Analytics, etc.)
8. Configure domain and hosting

## Deployment

This site can be deployed to:
- **Vercel** (Recommended for Next.js)
- **Netlify**
- **AWS Amplify**
- **Any Node.js hosting**

### Quick Deploy to Vercel:

```bash
npm install -g vercel
vercel
```

## License

Proprietary - Sukha Ayurveda

## Support

For questions or support, contact the development team.
