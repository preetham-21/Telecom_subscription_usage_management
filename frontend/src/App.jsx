import { useContext } from "react";
import { BrowserRouter as Router } from "react-router-dom";
import { AuthProvider, AuthContext } from "./context/AuthContext";
import AppRoutes from "./routes/AppRoutes";
import Navbar from "./components/Navbar";
import "./styles/global.css";

const AppContent = () => {
  const { user } = useContext(AuthContext);

  return (
    <div className="app-shell">
      {user && <Navbar />}
      <AppRoutes />
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <Router>
        <AppContent />
      </Router>
    </AuthProvider>
  );
}

export default App;
