import Navigation from '@/components/Navigation'
import styles from './page.module.css'

export default function Home() {
  return (
    <main>
      <Navigation />

      {/* Hero Section */}
      <section id="home" className={styles.hero}>
        <div className={styles.heroOverlay}></div>
        <div className={styles.heroContent}>
          <h1 className={styles.heroTitle}>SUKHA AYURVEDA</h1>
          <p className={styles.heroSubtitle}>
            In the heart of the Illiez valley, come and discover Ayurvedic and energetic body treatments
          </p>
          <div className={styles.heroButtons}>
            <a href="#contact" className="btn">Book an Appointment</a>
            <a href="#ayurveda" className="btn btn-secondary">Discover Our Treatments</a>
          </div>
        </div>
      </section>

      {/* Introduction Section */}
      <section className={`section ${styles.intro}`}>
        <div className="container">
          <div className={styles.introContent}>
            <div className={styles.introText}>
              <h2>Personalized Ayurvedic Care</h2>
              <p>
                Each treatment is specifically adapted to your needs: energy balancing, pregnancy/postpartum,
                sleep disorder, stress, premenstrual/muscular/sciatica/arthritis pain, weight management,
                migraine, sports recovery, and more.
              </p>
              <p>
                Sound and sensory treatments are also available. These integrate the benefits of sounds
                and vibrations to touch. This holistic approach allows for a true inner connection and
                deep relaxation.
              </p>
              <div className={styles.accreditation}>
                <p className={styles.accreditationBadge}>ASCA Accredited Therapist</p>
              </div>
            </div>
            <div className={styles.introImage}>
              <div className={styles.imagePlaceholder}>
                <p>Ayurvedic Treatment Image</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Services Grid */}
      <section id="ayurveda" className={`section ${styles.services}`}>
        <div className="container">
          <h2 className="section-title">Our Treatments</h2>
          <p className="section-subtitle">
            Discover our range of specialized Ayurvedic and sonosensory treatments tailored to your unique needs
          </p>

          <div className={styles.servicesGrid}>
            <div className={styles.serviceCard}>
              <div className={styles.serviceIcon}>🌿</div>
              <h3>Ayurvedic Care</h3>
              <p>
                Traditional Ayurvedic treatments adapted to your specific needs.
                Experience energy balancing, deep relaxation, and holistic healing.
              </p>
              <a href="#ayurveda" className={styles.serviceLink}>
                Discover the treatments →
              </a>
            </div>

            <div className={styles.serviceCard}>
              <div className={styles.serviceIcon}>👶</div>
              <h3>Motherhood Support</h3>
              <p>
                Specialized care for pregnancy and postpartum. Gentle treatments
                to support you through this beautiful journey.
              </p>
              <a href="#motherhood" className={styles.serviceLink}>
                Find out more →
              </a>
            </div>

            <div className={styles.serviceCard}>
              <div className={styles.serviceIcon}>🎵</div>
              <h3>Sonosensory Treatment</h3>
              <p>
                Unique treatments integrating sounds and vibrations with touch
                for deep relaxation and inner connection.
              </p>
              <a href="#sonosensory" className={styles.serviceLink}>
                Discover sonosensory →
              </a>
            </div>

            <div className={styles.serviceCard}>
              <div className={styles.serviceIcon}>⚡</div>
              <h3>Sports & Recovery</h3>
              <p>
                Specialized treatments for athletes and active individuals.
                Enhance performance and accelerate recovery.
              </p>
              <a href="#sports" className={styles.serviceLink}>
                Learn more →
              </a>
            </div>
          </div>
        </div>
      </section>

      {/* Sonosensory Section */}
      <section id="sonosensory" className={`section ${styles.sonosensory}`}>
        <div className="container">
          <div className={styles.sonosensoryContent}>
            <div className={styles.sonosensoryImage}>
              <div className={styles.imagePlaceholder}>
                <p>Sonosensory Treatment Image</p>
              </div>
            </div>
            <div className={styles.sonosensoryText}>
              <h2>Sonosensory Treatments</h2>
              <p>
                Sound and sensory treatments integrate the therapeutic benefits of sounds and
                vibrations with the healing power of touch. This innovative holistic approach
                allows for a true inner connection and promotes deep relaxation.
              </p>
              <ul className={styles.benefitsList}>
                <li>Deep relaxation and stress relief</li>
                <li>Enhanced energy flow and balance</li>
                <li>Improved sleep quality</li>
                <li>Emotional release and healing</li>
                <li>Heightened body awareness</li>
              </ul>
              <a href="#contact" className="btn">Book Your Session</a>
            </div>
          </div>
        </div>
      </section>

      {/* Conditions Treated */}
      <section className={`section ${styles.conditions}`}>
        <div className="container">
          <h2 className="section-title">Conditions We Address</h2>
          <p className="section-subtitle">
            Our treatments are specifically adapted to help with various health concerns
          </p>

          <div className={styles.conditionsGrid}>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>⚖️</span>
              <span>Energy Balancing</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>🤰</span>
              <span>Pregnancy & Postpartum</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>😴</span>
              <span>Sleep Disorders</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>😌</span>
              <span>Stress & Anxiety</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>💪</span>
              <span>Muscular Pain</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>🦴</span>
              <span>Sciatica & Arthritis</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>⚖️</span>
              <span>Weight Management</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>🤕</span>
              <span>Migraines</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>🏃</span>
              <span>Sports Recovery</span>
            </div>
            <div className={styles.conditionItem}>
              <span className={styles.conditionIcon}>🩸</span>
              <span>Premenstrual Pain</span>
            </div>
          </div>
        </div>
      </section>

      {/* Contact Section */}
      <section id="contact" className={`section ${styles.contact}`}>
        <div className="container">
          <h2 className="section-title">Get in Touch</h2>
          <p className="section-subtitle">
            Each situation is unique. Leave me a phone message or write to me at any time
            so that I can answer your questions. Some situations may require medical advice.
          </p>

          <div className={styles.contactContent}>
            <div className={styles.contactInfo}>
              <div className={styles.contactItem}>
                <h3>📍 Location</h3>
                <p>Illiez Valley</p>
              </div>
              <div className={styles.contactItem}>
                <h3>📞 Phone</h3>
                <p>Leave a message and I'll get back to you</p>
              </div>
              <div className={styles.contactItem}>
                <h3>✉️ Email</h3>
                <p>Contact us for personalized care</p>
              </div>
              <div className={styles.contactItem}>
                <h3>✓ Accreditation</h3>
                <p>ASCA Accredited Therapist</p>
              </div>
            </div>

            <div className={styles.contactForm}>
              <form>
                <input type="text" placeholder="Your Name" required />
                <input type="email" placeholder="Your Email" required />
                <input type="tel" placeholder="Your Phone" />
                <select required>
                  <option value="">Select Treatment Type</option>
                  <option value="ayurveda">Ayurvedic Care</option>
                  <option value="sonosensory">Sonosensory Treatment</option>
                  <option value="motherhood">Motherhood Support</option>
                  <option value="sports">Sports & Recovery</option>
                  <option value="other">Other</option>
                </select>
                <textarea placeholder="Your Message" rows={5} required></textarea>
                <button type="submit" className="btn">Send Message</button>
              </form>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className={styles.footer}>
        <div className="container">
          <div className={styles.footerContent}>
            <div className={styles.footerSection}>
              <h3>SUKHA AYURVEDA</h3>
              <p>Ayurvedic & Energetic Body Treatments</p>
              <p className={styles.footerAccreditation}>ASCA Accredited Therapist</p>
            </div>
            <div className={styles.footerSection}>
              <h4>Quick Links</h4>
              <ul>
                <li><a href="#ayurveda">Ayurveda</a></li>
                <li><a href="#sonosensory">Sonosensory</a></li>
                <li><a href="#prices">Prices</a></li>
                <li><a href="#contact">Contact</a></li>
              </ul>
            </div>
            <div className={styles.footerSection}>
              <h4>Location</h4>
              <p>Illiez Valley</p>
            </div>
          </div>
          <div className={styles.footerBottom}>
            <p>&copy; 2024 Sukha Ayurveda. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </main>
  )
}
