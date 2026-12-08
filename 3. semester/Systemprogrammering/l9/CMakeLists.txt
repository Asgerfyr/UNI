cmake_minimum_required(VERSION 3.10)

project(project LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Add include path
include_directories(${CMAKE_SOURCE_DIR}/inc)

# Create executable from source files
add_executable(main.exe
    src/main.cpp
)

