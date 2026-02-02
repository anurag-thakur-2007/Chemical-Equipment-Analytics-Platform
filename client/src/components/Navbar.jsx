import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { FaTasks, FaSignOutAlt, FaUser } from 'react-icons/fa';
import './Navbar.css';

const Navbar = () => {
  const { user, logout, isAuthenticated } = useAuth();

  return (
    <nav className="navbar">
      <div className="container navbar-content">
        <Link to="/" className="navbar-brand">
          <FaTasks />
          <span>Task Manager</span>
        </Link>
        
        {isAuthenticated && (
          <div className="navbar-menu">
            <div className="navbar-user">
              <FaUser />
              <span>{user?.username}</span>
            </div>
            <button onClick={logout} className="btn btn-outline btn-logout">
              <FaSignOutAlt />
              Logout
            </button>
          </div>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
