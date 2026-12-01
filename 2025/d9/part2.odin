package main

import "core:fmt"
import "core:os"
import "core:strconv"
import "core:strings"

main :: proc() {
	data, ok := os.read_entire_file_from_filename_or_err("sample.txt")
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
		pointA := points[i]
		prev_i := (i - 1 + len(points)) % len(points)
		next_i := (i + 1) % len(points)
		prev := points[prev_i]
		next := points[next_i]

		fmt.printfln(
			"Point (%i, %i), Prev is (%i, %i), Next is (%i, %i)",
			pointA.x,
			pointA.y,
			prev.x,
			prev.y,
			next.x,
			next.y,
		)

		horizontal := prev if prev.y == pointA.y else next
		vertical := prev if prev.x == pointA.x else next

		horizontal_min := min(pointA.x, horizontal.x)
		horizontal_max := max(pointA.x, horizontal.x)
		vertical_min := min(pointA.y, vertical.y)
		vertical_max := max(pointA.y, vertical.y)

		for j := 0; j < i; j += 1 {
			pointB := points[j]
			fmt.printfln(
				"Checking points (%i, %i) and (%i, %i)",
				pointA.x,
				pointA.y,
				pointB.x,
				pointB.y,
			)

			if horizontal_min <= pointB.x &&
			   pointB.x <= horizontal_max &&
			   vertical_min <= pointB.y &&
			   pointB.y <= vertical_max {
				fmt.printfln("Valid points!")
				area := (abs(pointA.x - pointB.x) + 1) * (abs(pointA.y - pointB.y) + 1)
				max_rect_area = max(max_rect_area, area)
			}
		}
	}

	fmt.println(max_rect_area)
}
