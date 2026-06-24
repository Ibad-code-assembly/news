import React, { useState, useEffect } from 'react';
import './CategoryFilter.css';

/**
 * CategoryFilter Component
 *
 * Displays clickable category buttons for filtering news articles.
 * - Shows 7 categories: technology, business, science, health, sports, entertainment, general
 * - Selected category is highlighted
 * - Clicking a category triggers search with that filter
 * - Default: all categories (no filter)
 */
const CategoryFilter = ({ onCategoryChange, selectedCategory }) => {
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch available categories from API
    const fetchCategories = async () => {
      try {
        const response = await fetch('/api/categories');
        const data = await response.json();

        if (data.status === 'success') {
          // Add "All" option to the beginning
          setCategories(['all', ...data.data.categories]);
        }
      } catch (error) {
        console.error('Failed to fetch categories:', error);
        // Fallback categories if API fails
        setCategories(['all', 'technology', 'business', 'science', 'health', 'sports', 'entertainment', 'general']);
      } finally {
        setLoading(false);
      }
    };

    fetchCategories();
  }, []);

  const handleCategoryClick = (category) => {
    const categoryValue = category === 'all' ? null : category;
    onCategoryChange(categoryValue);
  };

  if (loading) {
    return <div className="category-filter loading">Loading categories...</div>;
  }

  return (
    <div className="category-filter">
      <div className="category-label">Category:</div>
      <div className="category-chips">
        {categories.map((category) => (
          <button
            key={category}
            className={`category-chip ${
              (category === 'all' && !selectedCategory) ||
              (category !== 'all' && selectedCategory === category)
                ? 'active'
                : ''
            }`}
            onClick={() => handleCategoryClick(category)}
            aria-label={`Filter by ${category}`}
          >
            {category.charAt(0).toUpperCase() + category.slice(1)}
          </button>
        ))}
      </div>
    </div>
  );
};

export default CategoryFilter;
