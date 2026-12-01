package main

import "core:fmt"

import "core:os"
import "core:strings"
import "core:strconv"
import "core:math"
import "core:slice"

read_file_by_lines_in_whole :: proc(filepath: string) -> [dynamic]string {
	data, ok := os.read_entire_file(filepath, context.allocator)
	if !ok {
		// could not read file
		return {}
	}
	defer delete(data, context.allocator)

	res : [dynamic]string = nil
	it := string(data)
	for line in strings.split_lines_iterator(&it) {
		// process line
		stable_line := strings.clone(strings.trim(line, " \t\n\r\v\f"))
		append(&res, stable_line)
	}

	return res
}

AdjacencyListGraph :: map[int][dynamic]int
Update :: [dynamic]int


// returns all X positions
process_lines :: proc(lines: [dynamic]string) -> (g: AdjacencyListGraph, update_list: [dynamic]Update, ok: bool) {
	i : int = 0
	for i < len(lines) {
		if lines[i] == "" {
			break;
		}

		// Parse line in the form of "<number>|<number>"
		numbers_as_str, ok := strings.split(lines[i], "|")
		if ok != .None {
			return g, update_list, true
		}
		
		a := strconv.parse_int(numbers_as_str[0]) or_return
		b := strconv.parse_int(numbers_as_str[1]) or_return

		neighbors, exists := &g[a]
		if !exists {
			g[a] = make([dynamic]int, 0)
			append(&g[a], b)
		} else {
			append(neighbors, b)
		}

		i += 1
	}

	// skip empty line
	i += 1
	for i < len(lines) {
		// Parse update list
		update_list_str, ok := strings.split(lines[i], ",")
		if ok != .None {
			return g, update_list, true
		}
		i += 1
	}

	return g, update_list, true
}

main :: proc() {
	lines : [dynamic]string = read_file_by_lines_in_whole("input.txt")
	g, update_list, ok := process_lines(lines)

	if !ok {
		fmt.println("Error when processing lines")
	}

	fmt.println(g)
	fmt.println(update_list)
}
