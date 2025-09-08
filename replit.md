# ESTRUCTURA FINANCIERA - Credit Application Platform

## Overview

ESTRUCTURA FINANCIERA is a French financial services website offering online loan applications and credit simulation tools. The platform provides a complete user experience for personal loans, automotive financing, and home improvement credits. Built as a static frontend application with a Python development server, it focuses on user-friendly loan simulation, application processing, and customer support through an integrated FAQ system.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses a **multi-page static website architecture** with vanilla HTML, CSS, and JavaScript. This approach was chosen for simplicity, fast loading times, and easy deployment without complex build processes. Each page serves a specific purpose in the loan application workflow:

- **Landing page (index.html)** - Main entry point with loan products overview
- **Credit simulator (simulateur.html)** - Interactive loan calculation tool
- **Application form (demande.html)** - User loan application submission
- **FAQ page (faq.html)** - Customer support and frequently asked questions

### Styling and Design System
The platform implements a **consistent design system** using CSS custom properties (CSS variables) for color management and typography. The design uses:

- **Google Fonts integration** for Open Sans and Inter font families
- **CSS custom properties** for consistent theming with a green-based color palette
- **Responsive design patterns** with mobile-first approach
- **Component-based CSS** for reusable interface elements

### Development Server
A **custom Python HTTP server** (server.py) handles local development needs:

- **Static file serving** with proper MIME type handling
- **Development-optimized caching** with disabled cache headers for rapid iteration
- **Custom 404 handling** with branded error pages
- **URL routing** that defaults to index.html for the root path

This approach provides a lightweight development environment without the overhead of complex web frameworks while maintaining professional development practices.

## External Dependencies

### Third-party Services
- **Google Fonts API** - Typography services for Open Sans and Inter font families
- **Google Fonts preconnect** - Performance optimization for font loading

### Technology Stack
- **Python 3** - Development server runtime
- **HTML5/CSS3/JavaScript** - Frontend technologies
- **HTTP Server module** - Python's built-in web server for development

### Browser Dependencies
- **Modern browser support** - Requires browsers supporting CSS custom properties and modern JavaScript features
- **Responsive viewport support** - Mobile and desktop browser compatibility

The architecture prioritizes simplicity and maintainability while providing a professional user experience for loan applications and credit simulations.