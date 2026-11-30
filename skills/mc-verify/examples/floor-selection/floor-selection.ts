class FloorSelection {
  private currentFloor: number;
  private latestRequestId = 0n;

  constructor(initialFloor: number, private readonly loadFloor: (floor: number) => Promise<void>) {
    this.currentFloor = initialFloor;
  }

  get displayedFloor(): number {
    return this.currentFloor;
  }

  async selectFloor(floor: number): Promise<void> {
    const requestId = ++this.latestRequestId;
    await this.loadFloor(floor);

    if (requestId === this.latestRequestId) {
      this.currentFloor = floor;
    }
  }
}

export { FloorSelection };
