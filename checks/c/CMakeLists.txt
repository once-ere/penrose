cmake_minimum_required(VERSION 3.15)
project(m31 C)
add_executable(verify main.c)
target_compile_options(verify PRIVATE -Wall -Wextra -ftrapv)
