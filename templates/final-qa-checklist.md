# Final quality assurance

One copy per deliverable file. Attach the tool reports named in `references/quality-control.md`.

File:                          Specification:                          Checked by:

## Automated

- [ ] Container, codec, size, frame rate, pixel format and colour tags match the specification
- [ ] Duration matches to the frame
- [ ] Integrated loudness and true peak within target, measured on the encoded file
- [ ] No unexplained black, frozen, duplicated, dropped or flickering frames
- [ ] Flash screening passes

## Watched by a person

- [ ] Start to end at full size with sound
- [ ] Start to end muted: the message is still understood
- [ ] On a phone-sized screen: all text readable
- [ ] Every claim and legal line correct and on screen long enough
- [ ] Brand name, product name and address spelled correctly
- [ ] Captions match the voice

## Handover

- [ ] Sources open on a second machine, or the missing dependency is listed
- [ ] Licence ledger complete for every asset in the file
- [ ] `delivery_manifest.py verify` passes on the delivered folder
