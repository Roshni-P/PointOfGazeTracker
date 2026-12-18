cmake_minimum_required(VERSION 4.2)
project(GazeTracker)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(OpenCV_DIR "/home/user/anaconda3/envs/PointOfGazeConda/lib/cmake/opencv4")
find_package(OpenCV REQUIRED)

find_package(Python COMPONENTS Interpreter Development REQUIRED)
find_package(pybind11 CONFIG REQUIRED)

file(GLOB_RECURSE SOURCES "src/*.cpp")
file(GLOB_RECURSE HEADERS "include/*.h")

# Create Python shared module (.so)
pybind11_add_module(GazeTracker
    ${SOURCES}
    ${HEADERS}
)

target_include_directories(GazeTracker PRIVATE
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/src
    ${OpenCV_INCLUDE_DIRS}
)

# Link OpenCV
target_link_libraries(GazeTracker PRIVATE
    ${OpenCV_LIBS}
)

# Output directory
set_target_properties(GazeTracker PROPERTIES
    LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
)
