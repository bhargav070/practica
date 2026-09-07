import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";

type Props = {
  open: boolean;
  onStay: () => void;
  onAbandon: () => void;
  title?: string;
  description?: string;
};

/** Confirm leaving an in-progress practice / mock / mission set. */
export default function LeaveTestDialog({
  open,
  onStay,
  onAbandon,
  title = "Leave this test?",
  description = "If you abandon now, no score or results will be saved. You can start a new set anytime.",
}: Props) {
  return (
    <Dialog
      open={open}
      onOpenChange={(next) => {
        if (!next) onStay();
      }}
    >
      <DialogContent className="max-w-md" onPointerDownOutside={(e) => e.preventDefault()}>
        <DialogHeader>
          <DialogTitle>{title}</DialogTitle>
          <DialogDescription>{description}</DialogDescription>
        </DialogHeader>
        <DialogFooter className="flex flex-col-reverse gap-2 sm:flex-row sm:justify-end">
          <button
            type="button"
            onClick={onStay}
            className="rounded-md border border-border bg-background px-4 py-2 text-[13px] font-medium hover:bg-secondary"
          >
            Stay
          </button>
          <button
            type="button"
            onClick={onAbandon}
            className="rounded-md border border-destructive/40 bg-destructive/10 px-4 py-2 text-[13px] font-semibold text-destructive hover:bg-destructive/15"
          >
            Abandon test
          </button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
