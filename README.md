# OpenCV Dice Counting Tool for C++ Builder Integration

A Python-based computer vision tool built using **OpenCV** and **NumPy** to detect and count dice (or similar structured objects) in images based on binary thresholding, morphological filtering, and bounding box dimensions.

This tool is designed to be executed as an external module or subprocess called directly from **C++ Builder** applications via command-line arguments.

\---

## Features

* **C++ Builder Compatible:** Easy integration with C++ Builder applications using process execution functions such as `ShellExecute`, `CreateProcess`, or `system()`.
* **Image Processing Pipeline:** Converts input images to grayscale and performs inverted binary thresholding (`cv2.THRESH\\\_BINARY\\\_INV`).
* **Noise Reduction:** Applies morphological opening (`MORPH\\\_OPEN`) and closing (`MORPH\\\_CLOSE`) using a $3\\times3$ kernel to clean background noise and smooth object boundaries.
* **Bounding Box Filtering:** Detects external contours and filters candidates by validating bounding box width (`w`) and height (`h`) against defined thresholds (`min\\\_size` to `max\\\_size`).
* **Visual Annotation \& Export:** Draws green bounding rectangles around valid objects, logs total object counts to `stdout`, and saves the annotated image to disk.

\---

## Prerequisites \& Dependencies

* **Python 3.x** (installed and added to System `PATH`)
* `opencv-python`
* `numpy`

Install required Python libraries:

```bash
pip install opencv-python numpy
```

\---

## Command-Line Usage

Run the script from the command line by supplying three positional arguments:

```bash
python GOODREAD2.py <thr> <min\\\_size> <max\\\_size>
```

### Parameters

|Parameter|Type|Description|
|-|-|-|
|`thr`|`int`|Binary threshold cutoff value (0–255) for `cv2.THRESH\\\_BINARY\\\_INV`.|
|`min\\\_size`|`int`|Minimum width (`w`) and height (`h`) in pixels for target objects.|
|`max\\\_size`|`int`|Maximum width (`w`) and height (`h`) in pixels for target objects.|

\---

## C++ Builder Integration Example

Below is a code snippet demonstrating how to call this Python script from a **C++ Builder** application using `CreateProcess` or `system()`:

```cpp
#include <vcl.h>
#include <windows.h>
#include <iostream>

void ExecutePythonCounter(int threshold, int minSize, int maxSize)
{
    // Build command line string
    AnsiString command = "python GOODREAD2.py " + 
                         IntToStr(threshold) + " " + 
                         IntToStr(minSize) + " " + 
                         IntToStr(maxSize);

    // Call Python script
    system(command.c\\\_str());
}
```

\---

## Image Processing Workflow

1. **Load Image:** Reads image from `IMG\\\_PATH` (`D:\\\\CountDice.bmp`).
2. **Grayscale Conversion:** Converts color image into a single-channel grayscale image.
3. **Thresholding:** Applies `cv2.THRESH\\\_BINARY\\\_INV` to isolate foreground target objects.
4. **Morphological Filtering:** Uses `cv2.MORPH\\\_OPEN` and `cv2.MORPH\\\_CLOSE` with a $3\\times3$ kernel for noise reduction.
5. **Contour Extraction:** Detects external contours (`cv2.RETR\\\_EXTERNAL`) and computes bounding boxes (`cv2.boundingRect`).
6. **Dimension Filtering:** Retains objects where `min\\\_size <= w <= max\\\_size` and `min\\\_size <= h <= max\\\_size`.
7. **Output:** Prints total object count to stdout and saves annotated result to `OUT\\\_PATH` (`D:\\\\CountDice2.bmp`).

