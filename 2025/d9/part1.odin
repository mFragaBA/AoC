package main

import "core:fmt"
import "core:os"
import "core:strconv"
import "core:strings"

main :: proc() {
	data, ok := os.read_entire_file_from_filename_or_err("input.txt")
	if ok != nil {
		os.exit(1)
	}

	defer delete(data, context.allocator)

	Point :: struct {
		x, y: int,
	}

	lines := string(data)
	points := [dynamic]Point{}
	max_rect_area := 0
	for line in strings.split_lines_iterator(&lines) {
		point_coords, _ := strings.split_n(line, ",", 2)
		x, _ := strconv.parse_int(point_coords[0])
		y, _ := strconv.parse_int(point_coords[1])
		append(&points, Point{x, y})
	}

	for i := 0; i < len(points); i += 1 {
		for j := 0; j < i; j += 1 {
			pointA := points[i]
			pointB := points[j]

			area := (abs(pointA.x - pointB.x) + 1) * (abs(pointA.y - pointB.y) + 1)
			max_rect_area = max(max_rect_area, area)
		}
	}

	fmt.println(max_rect_area)
}
