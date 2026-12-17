cmake_minimum_required(VERSION 4.2)
project(PointOfGazeTracker)

set(CMAKE_CXX_STANDARD 17)

set(OPENCV_DIR "/home/user/anaconda3/envs/PointOfGazeConda/lib/cmake/opencv4")

find_package(OpenCV REQUIRED)

file(GLOB_RECURSE SOURCES "src/*.cpp")
file(GLOB_RECURSE HEADERS "include/*.h")

# Create executable
add_executable(PointOfGazeTracker ${SOURCES} ${HEADERS})

source_group(TREE ${PROJECT_SOURCE_DIR} FILES ${SOURCES} ${HEADERS})

# Link OpenCV
target_link_libraries(PointOfGazeTracker PRIVATE 
	${OpenCV_LIBS})

# Target paths to include
target_include_directories(PointOfGazeTracker PUBLIC
	${CMAKE_SOURCE_DIR}/src 
	${CMAKE_SOURCE_DIR}/include
)

set(OpenCV_BIN_DIR "/home/user/anaconda3/envs/PointOfGazeConda/bin")

add_custom_command(TARGET PointOfGazeTracker POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_if_different
    "${OpenCV_BIN_DIR}/$<$<CONFIG:Debug>:debug>$<$<CONFIG:Release>:release>/opencv_world4140$<$<CONFIG:Debug>:d>.dll"
    $<TARGET_FILE_DIR:PointOfGazeTracker>
)
