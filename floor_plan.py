import ezdxf
import matplotlib.pyplot as plt
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

def create_floor_plan():
    # 1. Create a new DXF drawing (AutoCAD compatible)
    doc = ezdxf.new('R2010')
    msp = doc.modelspace()

    # 2. Setup structural layers
    doc.layers.new(name='WALLS', dxfattribs={'color': 7})      # White/Black walls
    doc.layers.new(name='LABELS', dxfattribs={'color': 2})     # Yellow text

    # Global wall thickness parameter (0.23m)
    t = 0.23 

    def draw_room(name, x1, y1, x2, y2):
        """Draws room boundaries with thickness and applies centered dimension labels"""
        # Add walls
        msp.add_lwpolyline([(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)], 
                           dxfattribs={'layer': 'WALLS', 'const_width': t})
        
        # Center coordinates for text labels
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        
        # Room Name
        msp.add_text(name, dxfattribs={'layer': 'LABELS', 'height': 0.3}).set_placement(
            (cx, cy), align=ezdxf.enums.TextEntityAlignment.CENTER
        )
        
        # Room Dimensions
        width, height = round(abs(x2 - x1), 2), round(abs(y2 - y1), 2)
        dim_text = f"{width}m x {height}m"
        msp.add_text(dim_text, dxfattribs={'layer': 'LABELS', 'height': 0.18}).set_placement(
            (cx, cy - 0.4), align=ezdxf.enums.TextEntityAlignment.CENTER
        )

    # --- LAYOUT MATRIX (Total Area: 10m x 9m) ---
    draw_room("LIVING ROOM", 0, 0, 5, 4.5)
    draw_room("KITCHEN",     0, 4.5, 5, 9)
    draw_room("BEDROOM 1",   5, 0, 10, 4)
    draw_room("BATHROOM",    5, 4, 10, 5.5)
    draw_room("BEDROOM 2",   5, 5.5, 10, 9)

    # Save output DXF file
    dxf_filename = "residential_floor_plan.dxf"
    doc.saveas(dxf_filename)
    print(f"🎉 CAD File saved successfully as '{dxf_filename}'")

    # --- AUTOMATIC IMAGE RENDERING ---
    try:
        fig = plt.figure()
        ax = fig.add_axes([0, 0, 1, 1])
        ctx = RenderContext(doc)
        out = MatplotlibBackend(ax)
        Frontend(ctx, out).draw_layout(msp, finalize=True)
        
        img_filename = "blueprint_preview.png"
        fig.savefig(img_filename, dpi=300)
        plt.close(fig)
        print(f"🖼️ Visual preview image saved as '{img_filename}'")
    except Exception as e:
        print(f"Could not generate preview image automatically: {e}")

if __name__ == "__main__":
    create_floor_plan()