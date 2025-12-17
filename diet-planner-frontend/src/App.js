import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

// Force cache refresh - timestamp: ${Date.now()}

// Configure axios base URL
const API_BASE_URL = 'http://127.0.0.1:5000';
axios.defaults.baseURL = API_BASE_URL;

function App() {
    const [currentView, setCurrentView] = useState('home');
    const [user, setUser] = useState(null);
    const [dietPlan, setDietPlan] = useState(null);
    const [loading, setLoading] = useState(false);
    const [selectedFoods, setSelectedFoods] = useState({
        breakfast: [],
        lunch: [],
        dinner: []
    });
    const [weeklyMealPlan, setWeeklyMealPlan] = useState(null);
    const [currentDay, setCurrentDay] = useState('Sunday');
    const [activeReminders, setActiveReminders] = useState([]);
    const [showNotification, setShowNotification] = useState(false);
    const [notificationMessage, setNotificationMessage] = useState('');

    const [registerForm, setRegisterForm] = useState({
        name: '',
        age: '',
        weight: '',
        height: '',
        health_conditions: '',
        password: ''
    });

    const [loginForm, setLoginForm] = useState({
        name: '',
        password: ''
    });

    // Notification system
    const showNotificationMessage = (message, type = 'success') => {
        setNotificationMessage({ text: message, type });
        setShowNotification(true);
        setTimeout(() => setShowNotification(false), 4000);
    };

    // Auto-check reminders every minute
    useEffect(() => {
        if (activeReminders.length > 0) {
            const interval = setInterval(() => {
                const now = new Date();
                const currentTime = now.toTimeString().slice(0, 5);
                
                activeReminders.forEach(reminder => {
                    if (reminder.times.includes(currentTime)) {
                        showNotificationMessage(reminder.message, 'reminder');
                    }
                });
            }, 60000);

            return () => clearInterval(interval);
        }
    }, [activeReminders]);

    const handleRegister = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            await axios.post('/register', {
                ...registerForm,
                age: parseInt(registerForm.age),
                weight: parseFloat(registerForm.weight),
                height: parseFloat(registerForm.height)
            });
            showNotificationMessage('🎉 Registration successful! Please login.');
            setCurrentView('login');
        } catch (error) {
            showNotificationMessage('Registration failed: ' + (error.response?.data?.error || error.message), 'error');
        }
        setLoading(false);
    };

    const handleLogin = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            const response = await axios.post('/login', loginForm);
            setUser({ id: response.data.user_id, name: loginForm.name });
            setCurrentView('dashboard');
            showNotificationMessage(`Welcome back, ${loginForm.name}! 👋`);
        } catch (error) {
            showNotificationMessage('Login failed: ' + (error.response?.data?.error || error.message), 'error');
        }
        setLoading(false);
    };

    const getDietPlan = async (budget = 300) => {
        setLoading(true);
        try {
            const response = await axios.post(`/ai_dietplan/${user.id}`, { budget });
            setDietPlan(response.data);
            setCurrentView('foodSelection');
            showNotificationMessage('🍎 Diet plan generated! Select your favorite foods.');
        } catch (error) {
            showNotificationMessage('Failed to get diet plan: ' + (error.response?.data?.error || 'Unknown error'), 'error');
        }
        setLoading(false);
    };

    const toggleFoodSelection = (food, mealType) => {
        setSelectedFoods(prev => {
            const currentMealFoods = prev[mealType] || [];
            const isSelected = currentMealFoods.some(f => f.food === food.food);
            
            if (isSelected) {
                return {
                    ...prev,
                    [mealType]: currentMealFoods.filter(f => f.food !== food.food)
                };
            } else {
                return {
                    ...prev,
                    [mealType]: [...currentMealFoods, food]
                };
            }
        });
    };

    const generateWeeklyPlan = () => {
        const hasSelectedFoods = Object.values(selectedFoods).some(meals => meals.length > 0);
        
        if (!hasSelectedFoods) {
            showNotificationMessage('Please select at least one food item!', 'error');
            return;
        }

        const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
        const weekPlan = {};
        
        days.forEach(day => {
            weekPlan[day] = {
                breakfast: selectedFoods.breakfast.length > 0 
                    ? selectedFoods.breakfast[Math.floor(Math.random() * selectedFoods.breakfast.length)] 
                    : null,
                lunch: selectedFoods.lunch.length > 0 
                    ? selectedFoods.lunch[Math.floor(Math.random() * selectedFoods.lunch.length)] 
                    : null,
                dinner: selectedFoods.dinner.length > 0 
                    ? selectedFoods.dinner[Math.floor(Math.random() * selectedFoods.dinner.length)] 
                    : null
            };
        });
        
        setWeeklyMealPlan(weekPlan);
        setCurrentView('weeklyPlan');
        showNotificationMessage('📅 Your 7-day meal plan is ready!');
    };

    const enableSmartReminders = () => {
        const reminders = [
            {
                type: 'water',
                message: '💧 Time to hydrate! Drink a glass of water',
                times: ['08:00', '10:00', '12:00', '15:00', '17:00', '19:00']
            },
            {
                type: 'meal',
                message: '🍽️ Meal time! Check your planned meal',
                times: ['08:00', '13:00', '19:00']
            },
            {
                type: 'exercise',
                message: '🏃‍♂️ Time for some light exercise!',
                times: ['07:00', '18:00']
            },
            {
                type: 'medication',
                message: '💊 Don\'t forget your medications',
                times: ['09:00', '21:00']
            }
        ];
        
        setActiveReminders(reminders);
        showNotificationMessage('🔔 Smart reminders activated! You\'ll receive notifications throughout the day.');
        setCurrentView('dashboard');
    };

    // Render Functions
    const renderHome = () => (
        <div className="home-page">
            <div className="home-container">
                <div className="hero-section">
                    <div className="hero-content">
                        <div className="hero-badge">
                            <span>AI-Powered</span>
                        </div>
                        <h1 className="hero-title">
                            <span className="gradient-text">Diet Planner</span>
                        </h1>
                        <p className="hero-description">
                            Get personalized diet recommendations based on your health conditions, 
                            preferences, and lifestyle with smart reminders to keep you on track.
                        </p>
                        <div className="hero-actions">
                            <button 
                                onClick={() => setCurrentView('register')} 
                                className="hero-btn primary-btn"
                            >
                                Get Started
                            </button>
                            <button 
                                onClick={() => setCurrentView('login')} 
                                className="hero-btn secondary-btn"
                            >
                                Login
                            </button>
                        </div>
                    </div>
                    
                    <div className="hero-visual">
                        <div className="floating-icons">
                            <div className="floating-icon icon-1">🥗</div>
                            <div className="floating-icon icon-2">🍎</div>
                            <div className="floating-icon icon-3">🥑</div>
                            <div className="floating-icon icon-4">🔔</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );

    const renderRegister = () => (
        <div className="register-page">
            <div className="register-container">
                <div className="register-card">
                    <div className="register-header">
                        <div className="register-icon">
                            <span>🚀</span>
                        </div>
                        <h2>Create Your Account</h2>
                        <p>Join thousands of users on their health journey</p>
                    </div>
                    
                    <form onSubmit={handleRegister} className="register-form">
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="text"
                                    placeholder="Enter your full name"
                                    value={registerForm.name}
                                    onChange={(e) => setRegisterForm({...registerForm, name: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Full Name</label>
                            </div>
                        </div>
                        
                        <div className="input-row">
                            <div className="input-group">
                                <div className="input-wrapper">
                                    <input
                                        type="number"
                                        placeholder="25"
                                        value={registerForm.age}
                                        onChange={(e) => setRegisterForm({...registerForm, age: e.target.value})}
                                        required
                                        className="modern-input"
                                    />
                                    <label className="input-label">Age</label>
                                </div>
                            </div>
                            <div className="input-group">
                                <div className="input-wrapper">
                                    <input
                                        type="number"
                                        placeholder="70"
                                        value={registerForm.weight}
                                        onChange={(e) => setRegisterForm({...registerForm, weight: e.target.value})}
                                        required
                                        className="modern-input"
                                    />
                                    <label className="input-label">Weight (kg)</label>
                                </div>
                            </div>
                        </div>
                        
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="number"
                                    placeholder="170"
                                    value={registerForm.height}
                                    onChange={(e) => setRegisterForm({...registerForm, height: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Height (cm)</label>
                            </div>
                        </div>
                        
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="text"
                                    placeholder="e.g., diabetes, hypertension"
                                    value={registerForm.health_conditions}
                                    onChange={(e) => setRegisterForm({...registerForm, health_conditions: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Health Conditions</label>
                            </div>
                        </div>
                        
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="password"
                                    placeholder="Create a strong password"
                                    value={registerForm.password}
                                    onChange={(e) => setRegisterForm({...registerForm, password: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Password</label>
                            </div>
                        </div>
                        
                        <button type="submit" className={`register-btn ${loading ? 'loading' : ''}`} disabled={loading}>
                            {loading ? (
                                <>
                                    <div className="btn-spinner"></div>
                                    <span>Creating Account...</span>
                                </>
                            ) : (
                                <>
                                    <span>CREATE ACCOUNT</span>
                                    <div className="btn-arrow">→</div>
                                </>
                            )}
                        </button>
                    </form>
                    
                    <div className="register-footer">
                        <p>Already have an account? 
                            <span className="login-link" onClick={() => setCurrentView('login')}>
                                Login here
                            </span>
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );

    const renderLogin = () => (
        <div className="login-page">
            <div className="login-container">
                <div className="login-card">
                    <div className="login-header">
                        <div className="login-icon">
                            <span>👋</span>
                        </div>
                        <h2>Welcome Back</h2>
                        <p>Continue your health journey</p>
                    </div>
                    
                    <form onSubmit={handleLogin} className="login-form">
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="text"
                                    placeholder="Enter your name"
                                    value={loginForm.name}
                                    onChange={(e) => setLoginForm({...loginForm, name: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Name</label>
                            </div>
                        </div>
                        
                        <div className="input-group">
                            <div className="input-wrapper">
                                <input
                                    type="password"
                                    placeholder="Enter your password"
                                    value={loginForm.password}
                                    onChange={(e) => setLoginForm({...loginForm, password: e.target.value})}
                                    required
                                    className="modern-input"
                                />
                                <label className="input-label">Password</label>
                            </div>
                        </div>
                        
                        <button type="submit" className={`login-btn ${loading ? 'loading' : ''}`} disabled={loading}>
                            {loading ? (
                                <>
                                    <div className="btn-spinner"></div>
                                    <span>Logging in...</span>
                                </>
                            ) : (
                                <>
                                    <span>LOGIN</span>
                                    <div className="btn-arrow">→</div>
                                </>
                            )}
                        </button>
                    </form>
                    
                    <div className="login-footer">
                        <p>Don't have an account? 
                            <span className="register-link" onClick={() => setCurrentView('register')}>
                                Register here
                            </span>
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );

    const renderDashboard = () => (
        <div className="dashboard-page">
            <div className="dashboard-wrapper">
                <div className="dashboard-header-section">
                    <div className="welcome-card">
                        <div className="welcome-content">
                            <h1>Welcome back, <span className="user-name">{user.name}</span>! 👋</h1>
                            <p>Ready to continue your health journey?</p>
                        </div>
                        <div className="header-controls">
                            {activeReminders.length > 0 && (
                                <div className="reminder-badge">
                                    <div className="pulse-dot"></div>
                                    <span>Smart Reminders Active</span>
                                </div>
                            )}
                            <button 
                                onClick={() => { setUser(null); setCurrentView('home'); }} 
                                className="logout-button"
                            >
                                Logout
                            </button>
                        </div>
                    </div>
                </div>

                <div className="main-features">
                    <div className="feature-card-modern meal-plans">
                        <div className="card-header">
                            <div className="feature-icon meal-icon">🍽️</div>
                            <h2>Customized Meal Plans</h2>
                        </div>
                        <p className="feature-description">
                            AI-powered diet plans based on your health profile and preferences
                        </p>
                        <div className="feature-stats">
                            <div className="stat-item">
                                <span className="stat-value">100+</span>
                                <span className="stat-name">Food Options</span>
                            </div>
                            <div className="stat-item">
                                <span className="stat-value">7</span>
                                <span className="stat-name">Day Planning</span>
                            </div>
                        </div>
                        <button 
                            onClick={() => getDietPlan(300)} 
                            className={`feature-action-btn generate-plan-btn ${loading ? 'loading' : ''}`}
                            disabled={loading}
                        >
                            {loading ? (
                                <>
                                    <div className="btn-spinner"></div>
                                    <span>Generating...</span>
                                </>
                            ) : (
                                <>
                                    <span>GENERATE PLAN</span>
                                    <div className="btn-icon">🚀</div>
                                </>
                            )}
                        </button>
                    </div>

                    <div className="feature-card-modern smart-reminders">
                        <div className="card-header">
                            <div className="feature-icon reminder-icon">🔔</div>
                            <h2>Smart Reminders</h2>
                        </div>
                        <p className="feature-description">
                            Intelligent notifications for water, meals, exercise, and medications
                        </p>
                        <div className="feature-stats">
                            <div className="stat-item">
                                <span className="stat-value">{activeReminders.length}</span>
                                <span className="stat-name">Active Reminders</span>
                            </div>
                            <div className="stat-item">
                                <span className="stat-value">24/7</span>
                                <span className="stat-name">Monitoring</span>
                            </div>
                        </div>
                        <button 
                            onClick={() => setCurrentView('smartReminders')} 
                            className="feature-action-btn setup-reminders-btn"
                        >
                            <span>SETUP REMINDERS</span>
                            <div className="btn-icon">⚡</div>
                        </button>
                    </div>
                </div>

                {weeklyMealPlan && (
                    <div className="quick-access-section">
                        <div className="quick-access-card">
                            <h3>Quick Access</h3>
                            <div className="quick-buttons">
                                <button 
                                    onClick={() => setCurrentView('weeklyPlan')} 
                                    className="quick-btn"
                                >
                                    📅 View Meal Plan
                                </button>
                                <button 
                                    onClick={() => setCurrentView('foodSelection')} 
                                    className="quick-btn"
                                >
                                    🍎 Modify Foods
                                </button>
                            </div>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );

    const renderFoodSelection = () => {
        const mealTypes = [
            { key: 'breakfast', label: 'Breakfast', meals: ['morning', 'breakfast'], icon: '🌅', color: 'breakfast' },
            { key: 'lunch', label: 'Lunch', meals: ['afternoon', 'lunch'], icon: '☀️', color: 'lunch' },
            { key: 'dinner', label: 'Dinner', meals: ['evening', 'dinner'], icon: '🌙', color: 'dinner' }
        ];
        
        return (
            <div className="page-container">
                <div className="food-selection-container">
                    <div className="food-selection-header">
                        <div className="header-content">
                            <h1>Select Your Preferred Foods</h1>
                            <p>Choose foods you enjoy for each meal time</p>
                        </div>
                        <div className="user-health-info">
                            <div className="health-badge">
                                <span className="badge-label">Age</span>
                                <span className="badge-value">{dietPlan.age}</span>
                            </div>
                            <div className="health-badge">
                                <span className="badge-label">BMI</span>
                                <span className="badge-value">{dietPlan.bmi}</span>
                            </div>
                            <div className="health-badge">
                                <span className="badge-label">Condition</span>
                                <span className="badge-value">{dietPlan.condition}</span>
                            </div>
                        </div>
                    </div>

                    {mealTypes.map(mealType => {
                        // Get unique foods for this meal type
                        const mealFoods = dietPlan.recommended_foods
                            .filter(food => mealType.meals.includes(food.meal.toLowerCase()))
                            .reduce((unique, food) => {
                                if (!unique.find(f => f.food === food.food)) {
                                    unique.push(food);
                                }
                                return unique;
                            }, []);

                        const selectedCount = selectedFoods[mealType.key]?.length || 0;

                        return (
                            <div key={mealType.key} className={`meal-category ${mealType.color}`}>
                                <div className="meal-category-header">
                                    <div className="meal-title-section">
                                        <div className="meal-icon">{mealType.icon}</div>
                                        <h2 className="meal-category-title">{mealType.label}</h2>
                                        <div className="selection-counter">
                                            {selectedCount > 0 && (
                                                <span className="counter-badge">{selectedCount} selected</span>
                                            )}
                                        </div>
                                    </div>
                                    <div className="meal-stats">
                                        <span className="available-count">{mealFoods.length} options available</span>
                                    </div>
                                </div>
                                
                                <div className="food-selection-grid">
                                    {mealFoods.length > 0 ? mealFoods.map((food, index) => {
                                        const isSelected = selectedFoods[mealType.key]?.some(f => f.food === food.food);
                                        return (
                                            <div 
                                                key={`${mealType.key}-${food.food}-${index}`}
                                                className={`food-option-card ${isSelected ? 'selected' : ''} ${mealType.color}-card`}
                                                onClick={() => toggleFoodSelection(food, mealType.key)}
                                            >
                                                <div className="food-card-header">
                                                    <h3 className="food-name">{food.food}</h3>
                                                    {isSelected && <div className="selection-check">✓</div>}
                                                </div>
                                                <div className="food-nutrition-info">
                                                    <div className="nutrition-item">
                                                        <span className="nutrition-label">Calories</span>
                                                        <span className="nutrition-value">150</span>
                                                    </div>
                                                    <div className="nutrition-item">
                                                        <span className="nutrition-label">Protein</span>
                                                        <span className="nutrition-value">5g</span>
                                                    </div>
                                                </div>
                                            </div>
                                        );
                                    }) : (
                                        <div className="no-foods-message">
                                            <div className="no-foods-icon">🍽️</div>
                                            <p>No foods available for {mealType.label.toLowerCase()}</p>
                                            <small>Try adjusting your health conditions or budget</small>
                                        </div>
                                    )}
                                </div>
                            </div>
                        );
                    })}

                    <div className="food-selection-summary">
                        <div className="selection-overview">
                            <h3>Selection Summary</h3>
                            <div className="summary-stats">
                                <div className="summary-item">
                                    <span className="summary-label">Breakfast</span>
                                    <span className="summary-count">{selectedFoods.breakfast?.length || 0} items</span>
                                </div>
                                <div className="summary-item">
                                    <span className="summary-label">Lunch</span>
                                    <span className="summary-count">{selectedFoods.lunch?.length || 0} items</span>
                                </div>
                                <div className="summary-item">
                                    <span className="summary-label">Dinner</span>
                                    <span className="summary-count">{selectedFoods.dinner?.length || 0} items</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div className="food-selection-actions">
                        <button 
                            onClick={() => setCurrentView('dashboard')} 
                            className="btn btn-outline"
                        >
                            ← Back to Dashboard
                        </button>
                        <button 
                            onClick={generateWeeklyPlan} 
                            className="btn btn-primary"
                            disabled={Object.values(selectedFoods).every(meals => meals.length === 0)}
                        >
                            Generate 7-Day Plan →
                        </button>
                    </div>
                </div>
            </div>
        );
    };

    const renderWeeklyPlan = () => {
        const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
        const todayPlan = weeklyMealPlan?.[currentDay];
        
        return (
            <div className="page-container">
                <div className="weekly-plan-container">
                    <div className="weekly-plan-header">
                        <button onClick={() => setCurrentView('foodSelection')} className="back-nav-btn">
                            ← Back
                        </button>
                        <h1>Your 7-Day Meal Plan</h1>
                        <button onClick={() => setCurrentView('smartReminders')} className="next-nav-btn">
                            Next →
                        </button>
                    </div>

                    <div className="day-navigation">
                        {days.map(day => (
                            <button 
                                key={day}
                                className={`day-nav-btn ${currentDay === day ? 'active' : ''}`}
                                onClick={() => setCurrentDay(day)}
                            >
                                {day}
                            </button>
                        ))}
                    </div>

                    <div className="meal-plan-content">
                        <div className="nutrition-dashboard">
                            <div className="nutrition-chart-container">
                                <div className="donut-chart">
                                    <div className="chart-center">
                                        <div className="total-calories">357 kcal</div>
                                    </div>
                                </div>
                                <div className="nutrition-legend">
                                    <div className="legend-item">
                                        <div className="legend-color protein-color"></div>
                                        <span>40 g protein</span>
                                    </div>
                                    <div className="legend-item">
                                        <div className="legend-color carbs-color"></div>
                                        <span>0.03 kg carbs</span>
                                    </div>
                                    <div className="legend-item">
                                        <div className="legend-color fat-color"></div>
                                        <span>0.01 kg fat</span>
                                    </div>
                                    <div className="legend-item">
                                        <div className="legend-color other-color"></div>
                                        <span>0.04 kg protein</span>
                                    </div>
                                </div>
                            </div>
                            <p className="chart-description">
                                Tap a day above to view details. Selected meal is highlighted with nutritional information.
                            </p>
                        </div>

                        <div className="daily-meals-grid">
                            <div className="meal-card breakfast-card">
                                <h3>Breakfast</h3>
                                {todayPlan?.breakfast ? (
                                    <div className="meal-info">
                                        <h4>{todayPlan.breakfast.food}</h4>
                                        <div className="meal-stats">
                                            <span>78 kcal</span>
                                            <span>6 g protein</span>
                                        </div>
                                        <div className="meal-extras">
                                            <div className="extra-item">+ Oats • 150 kcal</div>
                                            <div className="extra-item">+ Poha • 150 kcal</div>
                                        </div>
                                    </div>
                                ) : (
                                    <div className="no-meal">No meal selected</div>
                                )}
                            </div>

                            <div className="meal-card lunch-card">
                                <h3>Lunch</h3>
                                {todayPlan?.lunch ? (
                                    <div className="meal-info">
                                        <h4>{todayPlan.lunch.food}</h4>
                                        <div className="meal-stats">
                                            <span>180 kcal</span>
                                            <span>10 g protein</span>
                                        </div>
                                        <div className="meal-extras">
                                            <div className="extra-item">+ Sprouts • 100 kcal</div>
                                            <div className="extra-item">+ Dal (Lentils) • 180 kcal</div>
                                        </div>
                                    </div>
                                ) : (
                                    <div className="no-meal">No meal selected</div>
                                )}
                            </div>

                            <div className="meal-card dinner-card">
                                <h3>Dinner</h3>
                                {todayPlan?.dinner ? (
                                    <div className="meal-info">
                                        <h4>{todayPlan.dinner.food}</h4>
                                        <div className="meal-stats">
                                            <span>99 kcal</span>
                                            <span>24 g protein</span>
                                        </div>
                                        <div className="meal-extras">
                                            <div className="extra-item">+ Soybeans • 170 kcal</div>
                                            <div className="extra-item">+ Turkey • 135 kcal</div>
                                        </div>
                                    </div>
                                ) : (
                                    <div className="no-meal">No meal selected</div>
                                )}
                            </div>
                        </div>
                    </div>

                    <div className="plan-action-buttons">
                        <button className="btn btn-outline regenerate-btn">
                            Regenerate (new week)
                        </button>
                        <button 
                            onClick={() => setCurrentView('smartReminders')} 
                            className="btn btn-primary continue-plan-btn"
                        >
                            Continue With This Plan
                        </button>
                    </div>
                </div>
            </div>
        );
    };

    const renderSmartReminders = () => (
        <div className="page-container">
            <div className="smart-reminders-container">
                <div className="reminders-header">
                    <button onClick={() => setCurrentView('weeklyPlan')} className="back-nav-btn">
                        ← Back
                    </button>
                    <h1>Smart Reminders Setup</h1>
                </div>

                <div className="reminders-grid">
                    <div className="reminder-type-card water-reminder">
                        <div className="reminder-icon">💧</div>
                        <h3>Water Reminders</h3>
                        <p>Stay hydrated with regular water intake notifications</p>
                        <div className="reminder-times">
                            <span className="time-badge">08:00</span>
                            <span className="time-badge">10:00</span>
                            <span className="time-badge">12:00</span>
                            <span className="time-badge">15:00</span>
                            <span className="time-badge">17:00</span>
                            <span className="time-badge">19:00</span>
                        </div>
                        <button className="btn btn-primary enable-btn">Enable</button>
                    </div>

                    <div className="reminder-type-card meal-reminder">
                        <div className="reminder-icon">🍽️</div>
                        <h3>Meal Reminders</h3>
                        <p>Never miss your planned meals with timely notifications</p>
                        <div className="reminder-times">
                            <span className="time-badge">08:00</span>
                            <span className="time-badge">13:00</span>
                            <span className="time-badge">19:00</span>
                        </div>
                        <button className="btn btn-primary enable-btn">Enable</button>
                    </div>

                    <div className="reminder-type-card exercise-reminder">
                        <div className="reminder-icon">🏃‍♂️</div>
                        <h3>Exercise Reminders</h3>
                        <p>Stay active with workout and movement reminders</p>
                        <div className="reminder-times">
                            <span className="time-badge">07:00</span>
                            <span className="time-badge">18:00</span>
                        </div>
                        <button className="btn btn-primary enable-btn">Enable</button>
                    </div>

                    <div className="reminder-type-card medication-reminder">
                        <div className="reminder-icon">💊</div>
                        <h3>Medication Reminders</h3>
                        <p>Never forget your medications with smart alerts</p>
                        <div className="reminder-times">
                            <span className="time-badge">09:00</span>
                            <span className="time-badge">21:00</span>
                        </div>
                        <button className="btn btn-primary enable-btn">Enable</button>
                    </div>
                </div>

                <div className="setup-complete-section">
                    <button 
                        onClick={enableSmartReminders} 
                        className="btn btn-primary btn-large complete-setup-btn"
                    >
                        Complete Setup & Activate All Reminders
                    </button>
                </div>
            </div>
        </div>
    );

    return (
        <div className="App">
            {/* Enhanced Notification System */}
            {showNotification && (
                <div className={`modern-notification ${notificationMessage.type}`}>
                    <div className="notification-icon">
                        {notificationMessage.type === 'success' && '✅'}
                        {notificationMessage.type === 'error' && '❌'}
                        {notificationMessage.type === 'reminder' && '🔔'}
                    </div>
                    <div className="notification-body">
                        <div className="notification-text">{notificationMessage.text}</div>
                        <div className="notification-progress"></div>
                    </div>
                    <button 
                        onClick={() => setShowNotification(false)}
                        className="notification-dismiss"
                    >
                        <span>×</span>
                    </button>
                </div>
            )}

            {/* Background Elements */}
            <div className="bg-elements">
                <div className="bg-circle circle-1"></div>
                <div className="bg-circle circle-2"></div>
                <div className="bg-circle circle-3"></div>
                <div className="bg-gradient-orb orb-1"></div>
                <div className="bg-gradient-orb orb-2"></div>
            </div>

            {/* Main Content */}
            {currentView === 'home' && renderHome()}
            {currentView === 'register' && renderRegister()}
            {currentView === 'login' && renderLogin()}
            {currentView === 'dashboard' && renderDashboard()}
            {currentView === 'foodSelection' && renderFoodSelection()}
            {currentView === 'weeklyPlan' && renderWeeklyPlan()}
            {currentView === 'smartReminders' && renderSmartReminders()}
        </div>
    );
}

export default App;