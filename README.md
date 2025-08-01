# 🖐️ Virtual Mouse using Hand Tracking

This project allows you to control your computer's mouse cursor using hand gestures tracked in real-time via your webcam. You can move the cursor by moving your index finger and simulate a click by pinching your thumb and index finger together.

It's a practical demonstration of how computer vision can create intuitive human-computer interfaces.

**(It's highly recommended to add a GIF here showing the project in action!)**
![Virtual Mouse Demo](https://i.imgur.com/your-demo.gif)

## ✨ Features

- **Cursor Control:** Move the mouse cursor by tracking the tip of your index finger.
- **Click Simulation:** Perform a left-click by bringing your thumb and index finger tips close together.
- **Real-time Performance:** Low latency tracking for a smooth user experience.
- **Visual Feedback:** The application window displays your webcam feed with hand landmarks drawn, so you can see what the computer sees.

## 🛠️ Technologies Used

- **Python**: The core programming language.
- **OpenCV**: For capturing and processing video from the webcam.
- **MediaPipe**: For high-fidelity hand and finger tracking.
- **PyAutoGUI**: For programmatically controlling the mouse movements and clicks.

## 🚀 Setup and Installation

Follow these steps to get the project running on your local machine.

### Prerequisites

- Python 3.8+
- A working webcam

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS / Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Usage

1.  Run the main script from your terminal:
    ```bash
    python main.py
    ```
2.  A window will open showing your webcam feed.
3.  Position your hand in front of the camera.
4.  Move your index finger to move the cursor.
5.  Pinch your thumb and index finger to click.
6.  To quit the application, make sure the webcam window is active and press the **'q'** key.

## ⚙️ How It Works

The application logic follows these steps:
1.  **Video Capture:** OpenCV captures video frames from the default webcam.
2.  **Hand Detection:** Each frame is processed by the MediaPipe Hands solution to detect hand landmarks.
3.  **Coordinate Mapping:** The coordinates of the index fingertip (Landmark #8) are mapped from the webcam's resolution to your computer's screen resolution.
4.  **Mouse Control:** PyAutoGUI uses these mapped coordinates to move the mouse cursor.
5.  **Click Detection:** The script calculates the Euclidean distance between the tips of the thumb (Landmark #4) and the index finger. If this distance falls below a certain threshold, a click is triggered via PyAutoGUI.