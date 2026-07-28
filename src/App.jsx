import Book from './components/Book';
import './App.css';

function App() {
  return (
    <div className="app-container">
      <div className="desk-background">
        <img src="/desk-nobook.png" alt="Desk Background" className="bg-image" />
      </div>
      <div className="content-overlay">
        <Book />
      </div>
    </div>
  );
}

export default App;
