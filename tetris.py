#!/usr/bin/env python3

import sys

class TetrisEngine:
    def __init__(self):
        self.width = 10
        self.height = 100
        self.grid = []
        self.reset_grid()
        
        self.pieces = {
            'Q': [(0, 0), (0, 1), (1, 0), (1, 1)],  # Square
            'Z': [(0, 0), (0, 1), (1, 1), (1, 2)],  # Z-piece
            'S': [(0, 1), (0, 2), (1, 0), (1, 1)],  # S-piece
            'T': [(0, 0), (0, 1), (0, 2), (1, 1)],  # T-piece
            'I': [(0, 0), (0, 1), (0, 2), (0, 3)],  # I-piece (horizontal)
            'L': [(0, 0), (1, 0), (2, 0), (2, 1)],  # L-piece
            'J': [(0, 1), (1, 1), (2, 0), (2, 1)]   # J-piece
        }
    
    def reset_grid(self):
        """Initialize empty grid"""
        self.grid = [[False for _ in range(self.width)] for _ in range(self.height)]
    
    def print_grid(self, max_rows=20):
        """Print the current grid state for debugging (shows bottom rows)"""
        print("\nCurrent grid (bottom rows):")
        print("  0123456789")
        
        # Find the highest non-empty row
        highest = 0
        for row in range(self.height):
            if any(self.grid[row]):
                highest = row
                break
        
        start_row = max(highest - 5, self.height - max_rows)
        
        for row in range(start_row, self.height):
            row_str = ""
            for col in range(self.width):
                row_str += "█" if self.grid[row][col] else "."
            print(f"{row:2d}{row_str}")
    
    def can_place_piece(self, piece_type, col, row):
        """Check if a piece can be placed at given position"""
        piece = self.pieces[piece_type]
        
        for dr, dc in piece:
            new_row = row + dr
            new_col = col + dc
            
            if new_col < 0 or new_col >= self.width:
                return False
            if new_row < 0 or new_row >= self.height:
                return False
            
            if self.grid[new_row][new_col]:
                return False
        
        return True
    
    def place_piece(self, piece_type, col):
        """Drop a piece from the top at given column"""
        print(f"\n--- Placing piece {piece_type} at column {col} ---")
        
        final_row = -1
        
        for row in range(self.height):
            if self.can_place_piece(piece_type, col, row):
                final_row = row
            else:
                break
        
        print(f"Piece will be placed at row {final_row}")
        
        if final_row >= 0:
            piece = self.pieces[piece_type]
            for dr, dc in piece:
                self.grid[final_row + dr][col + dc] = True
                print(f"  Placing block at ({final_row + dr}, {col + dc})")
        
        self.print_grid()
    
    def clear_full_rows(self):
        """Remove full rows and drop remaining blocks"""
        print("\nChecking for full rows...")
        
        # Check which rows are full
        full_rows = []
        for i, row in enumerate(self.grid):
            if all(row):
                full_rows.append(i)
                print(f"  Row {i} is full and will be cleared")
        
        if not full_rows:
            print("  No full rows to clear")
            return
        
        new_grid = []
        
        # Keep only non-full rows
        for row in self.grid:
            if not all(row):
                new_grid.append(row[:])
        
        # Add empty rows at the top
        rows_cleared = self.height - len(new_grid)
        for _ in range(rows_cleared):
            new_grid.insert(0, [False] * self.width)
        
        self.grid = new_grid
        print(f"  Cleared {rows_cleared} row(s)")
        self.print_grid()
    
    def get_height(self):
        """Calculate the height of the stack"""
        for row in range(self.height):
            if any(self.grid[row]):
                return self.height - row
        return 0
    
    def process_sequence(self, sequence):
        """Process a sequence of pieces and return final height"""
        print("\n" + "="*50)
        print(f"Processing sequence: {sequence}")
        print("="*50)
        
        self.reset_grid()
        
        pieces = sequence.strip().split(',')
        piece_count = 0
        
        for piece_str in pieces:
            if not piece_str:
                continue
            
            piece_count += 1
            print(f"\n[Piece #{piece_count}]")
            
            piece_type = piece_str[0]
            col = int(piece_str[1])
            
            self.place_piece(piece_type, col)
            self.clear_full_rows()
        
        height = self.get_height()
        print(f"\n*** Final height: {height} ***")
        return height


def main():
    """Main function to process input and generate output"""
    engine = TetrisEngine()
    
    lines = sys.stdin.read().strip().split('\n')
    
    for line in lines:
        if line.strip(): 
            height = engine.process_sequence(line)
            print(height)


if __name__ == "__main__":
    main()