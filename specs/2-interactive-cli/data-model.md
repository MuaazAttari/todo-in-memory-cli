# Data Model: Interactive CLI Mode for Todo App

## Interactive Session Entity

### Fields
- **menu_options**: List of dictionaries containing option number, emoji, label, and corresponding action function
- **current_selection**: Integer representing the user's menu selection
- **input_buffer**: String buffer for collecting user input
- **session_state**: Enum or string indicating the current interactive state

### Validation Rules
- **menu_options**: Must contain unique numbers for each option
- **current_selection**: Must be within the range of available menu options
- **session_state**: Must be one of predefined states (MENU, INPUT_PROMPT, PROCESSING, EXIT)

### State Transitions
- **Start**: Application starts in MENU state when no command-line arguments provided
- **Input Collection**: Transition from MENU to INPUT_PROMPT when option requires user input
- **Processing**: Transition from INPUT_PROMPT to PROCESSING when input is validated
- **Return to Menu**: Transition from PROCESSING back to MENU after action completion
- **Exit**: Transition to EXIT state when user selects exit option

## Menu Structure

### Menu Option Type
- **number**: Integer identifier for selection
- **emoji**: String containing the emoji prefix
- **label**: String containing the descriptive text
- **action**: Function reference to the corresponding action handler

### Navigation Flow
- Display menu options
- Wait for user input
- Validate input
- Execute corresponding action
- Return to menu or exit based on action result