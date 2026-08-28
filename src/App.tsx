import React from 'react'
import styles from './App.module.css'

export const App: React.FC = () => {
  return (
    <div className={styles.appContainer}>
      <main className={styles.card}>
        <span className={styles.badge}>Phase 1 Foundation</span>
        <h1 className={styles.title}>Football Player Comparison Engine</h1>
        <p className={styles.description}>
          Project environment scaffolded successfully with React 18, Vite, TypeScript, and modern CSS design tokens.
        </p>
      </main>
    </div>
  )
}

export default App
