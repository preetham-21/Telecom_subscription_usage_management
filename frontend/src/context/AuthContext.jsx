import { createContext, useState, useEffect } from "react";
import { jwtDecode } from "jwt-decode";

export const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);

  const clearAuth = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("role");
    setUser(null);
  };

  useEffect(() => {
    const token = localStorage.getItem("token");
    const role = localStorage.getItem("role");

    if (token && role) {
      setUser({ token, role });
      return;
    }

    if (token) {
      try {
        const decoded = jwtDecode(token);
        if (decoded?.role) {
          localStorage.setItem("role", decoded.role);
          setUser({ token, role: decoded.role });
          return;
        }
      } catch {
        clearAuth();
        return;
      }

      clearAuth();
    }
  }, []);

  const login = (token) => {
    try {
      const decoded = jwtDecode(token);
      const role = decoded?.role || "";
      localStorage.setItem("token", token);
      localStorage.setItem("role", role);
      setUser({ token, role });
    } catch {
      clearAuth();
      throw new Error("Invalid authentication token");
    }
  };

  const logout = () => {
    clearAuth();
  };

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};
