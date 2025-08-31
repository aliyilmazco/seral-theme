// Example JavaScript file to test the theme
import React, { useState, useEffect } from "react";

/**
 * A sample component to demonstrate syntax highlighting
 * @param {Object} props - Component properties
 * @returns {JSX.Element} The rendered component
 */
function ExampleComponent({ title = "Default Title", count = 0 }) {
  const [state, setState] = useState({
    isActive: false,
    data: null,
    items: [],
  });

  // Effect hook for demonstration
  useEffect(() => {
    console.log(`Component mounted with title: ${title}`);

    const fetchData = async () => {
      try {
        const response = await fetch("/api/data");
        const result = await response.json();

        setState((prevState) => ({
          ...prevState,
          data: result,
          isActive: true,
        }));
      } catch (error) {
        console.error("Error fetching data:", error);
      }
    };

    fetchData();
  }, [title]);

  const handleClick = (event) => {
    event.preventDefault();

    if (state.isActive) {
      setState((prev) => ({
        ...prev,
        isActive: !prev.isActive,
        items: [...prev.items, `Item ${Date.now()}`],
      }));
    }
  };

  const numbers = [1, 2, 3, 4, 5];
  const colors = {
    primary: "#007acc",
    secondary: "#f1c40f",
    danger: "#e74c3c",
  };

  return (
    <div className="example-component">
      <h1>{title}</h1>
      <p>Count: {count}</p>
      <button
        onClick={handleClick}
        disabled={!state.isActive}
        style={{ backgroundColor: colors.primary }}
      >
        Click me!
      </button>

      {state.items.length > 0 && (
        <ul>
          {state.items.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      )}

      {/* Regex example */}
      {/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/.test(
        "email@example.com"
      )}
    </div>
  );
}

export default ExampleComponent;
