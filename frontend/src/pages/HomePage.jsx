import { Link } from "react-router-dom";
import './HomePage.css'; 

function HomePage() {
  return (
    <div className="page-wrapper">
      
      {/* --- HEADER / NAVBAR --- */}
      <header className="main-header">
        <div className="container header-content">
          <div className="logo">Wevolve.</div>
          <nav className="main-nav">
            
          </nav>
        </div>
      </header>

      {/* --- HERO SECTION --- */}
      <section className="hero-section">
        <div className="container">
          <h1 className="hero-title">Intelligent Job Matching</h1>
          <p className="hero-description">
            Welcome to the Wevolve Job Platform. Our AI-driven engine connects 
            top talent with the perfect opportunities using multi-factor scoring 
            based on skills, location, and experience.
          </p>
        </div>
      </section>

      {/* --- MAIN ACTION CARDS --- */}
      <main className="main-content container">
        <div className="nav-grid">
          
          {/* Card 1: Job Management */}
          <div className="nav-card">
            <Link to="/jobs" className="nav-link">
              <div className="icon-circle">💼</div>
              <div className="card-text">
                <h2>Job Management</h2>
                <p>Create and manage job requirements. Define skills, experience, and salary ranges for open positions.</p>
              </div>
              <div className="card-arrow">→</div>
            </Link>
          </div>

          {/* Card 2: Candidate Matching */}
          <div className="nav-card">
            <Link to="/match" className="nav-link">
              <div className="icon-circle">🧩</div>
              <div className="card-text">
                <h2>Candidate Matching</h2>
                <p>Upload candidate profiles to instantly generate ranked matches with detailed compatibility scores.</p>
              </div>
              <div className="card-arrow">→</div>
            </Link>
          </div>

        </div>
      </main>

      {/* --- FOOTER --- */}
      <footer className="main-footer">
        <div className="container footer-content">
          <p>&copy; {new Date().getFullYear()} Wevolve Technologies. All rights reserved.</p>
          <div className="footer-links">
            <span>Privacy Policy</span>
            <span>Terms of Service</span>
          </div>
        </div>
      </footer>

    </div>
  );
}

export default HomePage;